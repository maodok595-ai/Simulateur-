"""
ScienceLab 3D - Application FastAPI
Backend principal pour la génération de simulations scientifiques 3D et vidéos
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
import os
import logging
from datetime import datetime

# Import des modules de simulation
from simulations import PhysicsSimulator, ChemistrySimulator, BiologySimulator, MathSimulator
from video_renderer import VideoRenderer

# Vérifier si OpenAI est disponible
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    logging.warning("OpenAI non disponible")

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialisation de l'application FastAPI
app = FastAPI(
    title="ScienceLab 3D",
    description="Plateforme de génération de simulations scientifiques 3D et vidéos HD/4K",
    version="1.0.0"
)

# Configuration des fichiers statiques et templates
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/videos", StaticFiles(directory="videos"), name="videos")
templates = Jinja2Templates(directory="templates")

# Initialisation des simulateurs
physics_sim = PhysicsSimulator()
chemistry_sim = ChemistrySimulator()
biology_sim = BiologySimulator()
math_sim = MathSimulator()
video_renderer = VideoRenderer()

# Initialisation OpenAI si disponible
openai_client = None
if OPENAI_AVAILABLE:
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        openai_client = OpenAI(api_key=api_key)
        logger.info("OpenAI configuré avec succès")
    else:
        logger.warning("OPENAI_API_KEY non définie")

# Paramètres valides par simulation
VALID_PARAMS = {
    'physics': {
        'free_fall': ['h0', 'v0', 'friction', 'k'],
        'projectile': ['v0', 'angle', 'h0'],
        'collision': ['m1', 'm2', 'v1', 'v2'],
        'orbit': ['a', 'e'],
        'harmonic': ['A', 'omega', 'phi']
    },
    'chemistry': {
        'water': [],
        'methane': [],
        'benzene': [],
        'reaction': ['Ea', 'delta_H']
    },
    'biology': {
        'dna': ['turns'],
        'membrane': ['radius'],
        'protein': ['n_residues']
    },
    'math': {
        'surface': ['function'],
        'curve': ['curve_type'],
        'sphere': ['radius'],
        'torus': ['R', 'r']
    }
}

def validate_parameters(domain: str, sim_type: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """Valide et filtre les paramètres selon le type de simulation"""
    if domain not in VALID_PARAMS:
        return {}
    
    if sim_type not in VALID_PARAMS[domain]:
        return {}
    
    valid_keys = VALID_PARAMS[domain][sim_type]
    return {k: v for k, v in params.items() if k in valid_keys}


class SimulationRequest(BaseModel):
    """Modèle de requête pour les simulations"""
    prompt: str = Field(..., description="Description de la simulation désirée")
    domain: str = Field(..., description="Domaine: physics, chemistry, biology, math")
    simulation_type: Optional[str] = Field(None, description="Type spécifique de simulation")
    parameters: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Paramètres de simulation")
    
    class Config:
        json_schema_extra = {
            "example": {
                "prompt": "Chute libre d'un objet depuis 100m avec frottement de l'air",
                "domain": "physics",
                "simulation_type": "free_fall",
                "parameters": {"h0": 100, "friction": True, "k": 0.1}
            }
        }


class SimulationResponse(BaseModel):
    """Modèle de réponse après simulation"""
    success: bool
    video_url: Optional[str] = None
    video_path: Optional[str] = None
    explanation: Optional[str] = None
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


def generate_scientific_explanation(prompt: str, domain: str, data: Dict) -> str:
    """
    Génère une explication scientifique avec OpenAI
    
    Args:
        prompt: description de la simulation
        domain: domaine scientifique
        data: données de simulation
        
    Returns:
        Explication scientifique détaillée
    """
    if not openai_client:
        return f"Simulation {domain} : {prompt}\n\nDonnées techniques disponibles dans la réponse JSON."
    
    try:
        system_prompt = f"""Tu es un expert scientifique en {domain}. 
        Génère une explication scientifique précise, pédagogique et professionnelle 
        pour la simulation décrite. Inclus les formules pertinentes et les concepts clés.
        Maximum 200 mots."""
        
        response = openai_client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Explique cette simulation: {prompt}\nDonnées: {str(data)[:500]}"}
            ],
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        logger.error(f"Erreur OpenAI: {e}")
        return f"Simulation {domain} générée avec succès. Explication IA non disponible."


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Page d'accueil avec formulaire de simulation"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/health")
async def health_check():
    """Vérification de santé de l'API"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "openai_available": openai_client is not None,
        "simulators": {
            "physics": True,
            "chemistry": True,
            "biology": True,
            "mathematics": True
        }
    }


@app.post("/simulate", response_model=SimulationResponse)
async def simulate(request: SimulationRequest):
    """
    Route principale de simulation
    
    Génère une simulation scientifique 3D et une vidéo MP4
    """
    try:
        logger.info(f"Nouvelle simulation: {request.domain} - {request.simulation_type}")
        
        # Valider les paramètres
        validated_params = validate_parameters(request.domain, request.simulation_type or '', request.parameters)
        
        data = None
        video_path = None
        
        # ===== PHYSIQUE =====
        if request.domain == "physics":
            if request.simulation_type == "free_fall":
                data = physics_sim.free_fall(**validated_params)
                video_path = video_renderer.render_physics_2d(data, "free_fall")
                
            elif request.simulation_type == "projectile":
                data = physics_sim.projectile_motion(**validated_params)
                video_path = video_renderer.render_physics_2d(data, "projectile")
                
            elif request.simulation_type == "collision":
                data = physics_sim.elastic_collision(**validated_params)
                video_path = video_renderer.render_physics_2d(data, "collision")
                
            elif request.simulation_type == "orbit":
                data = physics_sim.planetary_orbit(**validated_params)
                video_path = video_renderer.render_physics_2d(data, "orbit")
                
            elif request.simulation_type == "harmonic":
                data = physics_sim.simple_harmonic_motion(**validated_params)
                video_path = video_renderer.render_physics_2d(data, "harmonic")
            else:
                data = physics_sim.free_fall()
                video_path = video_renderer.render_physics_2d(data, "free_fall")
        
        # ===== CHIMIE =====
        elif request.domain == "chemistry":
            if request.simulation_type == "water":
                data = chemistry_sim.water_molecule()
                video_path = video_renderer.render_molecule_3d(data)
                
            elif request.simulation_type == "methane":
                data = chemistry_sim.methane_molecule()
                video_path = video_renderer.render_molecule_3d(data)
                
            elif request.simulation_type == "benzene":
                data = chemistry_sim.benzene_molecule()
                video_path = video_renderer.render_molecule_3d(data)
                
            elif request.simulation_type == "reaction":
                data = chemistry_sim.reaction_profile(**validated_params)
                video_path = video_renderer.render_physics_2d(data, "reaction")
            else:
                data = chemistry_sim.water_molecule()
                video_path = video_renderer.render_molecule_3d(data)
        
        # ===== BIOLOGIE =====
        elif request.domain == "biology":
            if request.simulation_type == "dna":
                data = biology_sim.dna_double_helix(**validated_params)
                video_path = video_renderer.render_dna_helix(data)
                
            elif request.simulation_type == "membrane":
                data = biology_sim.cell_membrane(**validated_params)
                video_path = video_renderer.render_3d_surface(data['outer_layer'])
                
            elif request.simulation_type == "protein":
                data = biology_sim.protein_alpha_helix(**validated_params)
                video_path = video_renderer.render_3d_curve(data['backbone'])
            else:
                data = biology_sim.dna_double_helix()
                video_path = video_renderer.render_dna_helix(data)
        
        # ===== MATHÉMATIQUES =====
        elif request.domain == "math":
            if request.simulation_type == "surface":
                func = validated_params.get("function", "sin")
                data = math_sim.surface_plot(function=func)
                video_path = video_renderer.render_3d_surface(data)
                
            elif request.simulation_type == "curve":
                curve_type = validated_params.get("curve_type", "helix")
                data = math_sim.parametric_curve_3d(curve_type=curve_type)
                video_path = video_renderer.render_3d_curve(data)
                
            elif request.simulation_type == "sphere":
                data = math_sim.sphere(**validated_params)
                video_path = video_renderer.render_3d_surface(data)
                
            elif request.simulation_type == "torus":
                data = math_sim.torus(**validated_params)
                video_path = video_renderer.render_3d_surface(data)
            else:
                data = math_sim.surface_plot()
                video_path = video_renderer.render_3d_surface(data)
        
        else:
            raise HTTPException(status_code=400, detail=f"Domaine inconnu: {request.domain}")
        
        explanation = generate_scientific_explanation(request.prompt, request.domain, data)
        
        video_filename = os.path.basename(video_path)
        video_url = f"/videos/{video_filename}"
        
        logger.info(f"Simulation réussie: {video_path}")
        
        return SimulationResponse(
            success=True,
            video_url=video_url,
            video_path=video_path,
            explanation=explanation,
            data=data
        )
        
    except Exception as e:
        logger.error(f"Erreur de simulation: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erreur de simulation: {str(e)}")


@app.get("/examples")
async def get_examples():
    """Retourne des exemples de requêtes de simulation"""
    return {
        "physics": [
            {
                "name": "Chute libre sans frottement",
                "request": {
                    "prompt": "Chute libre d'un objet depuis 100m",
                    "domain": "physics",
                    "simulation_type": "free_fall",
                    "parameters": {"h0": 100, "friction": False}
                }
            },
            {
                "name": "Mouvement de projectile",
                "request": {
                    "prompt": "Trajectoire d'un projectile lancé à 45°",
                    "domain": "physics",
                    "simulation_type": "projectile",
                    "parameters": {"v0": 50, "angle": 45}
                }
            },
            {
                "name": "Orbite elliptique",
                "request": {
                    "prompt": "Orbite planétaire elliptique",
                    "domain": "physics",
                    "simulation_type": "orbit",
                    "parameters": {"a": 1.5, "e": 0.4}
                }
            }
        ],
        "chemistry": [
            {
                "name": "Molécule d'eau",
                "request": {
                    "prompt": "Structure 3D de la molécule d'eau H2O",
                    "domain": "chemistry",
                    "simulation_type": "water",
                    "parameters": {}
                }
            },
            {
                "name": "Benzène",
                "request": {
                    "prompt": "Molécule de benzène avec liaisons aromatiques",
                    "domain": "chemistry",
                    "simulation_type": "benzene",
                    "parameters": {}
                }
            }
        ],
        "biology": [
            {
                "name": "Double hélice d'ADN",
                "request": {
                    "prompt": "Structure de l'ADN avec 3 tours d'hélice",
                    "domain": "biology",
                    "simulation_type": "dna",
                    "parameters": {"turns": 3}
                }
            }
        ],
        "math": [
            {
                "name": "Surface sinusoïdale",
                "request": {
                    "prompt": "Surface mathématique 3D sinusoïdale",
                    "domain": "math",
                    "simulation_type": "surface",
                    "parameters": {"function": "sin"}
                }
            },
            {
                "name": "Hélice 3D",
                "request": {
                    "prompt": "Courbe hélicoïdale en 3D",
                    "domain": "math",
                    "simulation_type": "curve",
                    "parameters": {"curve_type": "helix"}
                }
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
