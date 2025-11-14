# 🔬 ScienceLab 3D

Application web professionnelle de génération de simulations scientifiques 3D et vidéos HD/4K.

## 📋 Description

ScienceLab 3D est une plateforme web permettant de générer des simulations scientifiques réalistes en 3D dans les domaines suivants :

- **⚛️ Physique** : Chute libre, mouvements de projectiles, collisions, orbites planétaires, oscillateurs harmoniques
- **🧪 Chimie** : Structures moléculaires 3D (H₂O, CH₄, C₆H₆), profils de réaction
- **🧬 Biologie** : Double hélice d'ADN, membranes cellulaires, structures protéiques
- **📐 Mathématiques** : Surfaces 3D, courbes paramétriques, sphères, tores

## 🚀 Fonctionnalités

✅ Génération de simulations scientifiques précises basées sur des calculs physiques réels  
✅ Rendu vidéo MP4 HD avec animations 3D fluides  
✅ Explications scientifiques générées par IA (OpenAI)  
✅ Interface web intuitive avec Tailwind CSS  
✅ API REST complète avec documentation Swagger  
✅ Exemples prédéfinis pour démarrage rapide  

## 🛠️ Technologies

- **Backend** : FastAPI, Python 3.11+
- **Calculs scientifiques** : NumPy, SciPy
- **Visualisation** : Matplotlib, Manim
- **Rendu vidéo** : FFmpeg
- **IA** : OpenAI GPT-4
- **Frontend** : HTML5, Tailwind CSS, JavaScript

## 📦 Installation

### Prérequis

- Python 3.11+
- FFmpeg (pour le rendu vidéo)

### Installation des dépendances

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### Clé API OpenAI (optionnelle)

Pour activer les explications scientifiques générées par IA, configurez votre clé API OpenAI :

```bash
export OPENAI_API_KEY="votre-clé-api"
```

L'application fonctionne sans OpenAI, mais les explications seront alors basiques.

## 🎯 Utilisation

### Démarrer le serveur

```bash
python main.py
```

Ou avec uvicorn :

```bash
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

L'application sera accessible sur : `http://localhost:5000`

### Interface web

1. Accédez à `http://localhost:5000`
2. Sélectionnez un domaine scientifique
3. Choisissez le type de simulation
4. Ajustez les paramètres
5. Cliquez sur "Générer la simulation"
6. Visualisez et téléchargez la vidéo MP4

### API REST

Documentation interactive disponible sur : `http://localhost:5000/docs`

#### Exemple de requête

```bash
curl -X POST "http://localhost:5000/simulate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Chute libre avec frottement",
    "domain": "physics",
    "simulation_type": "free_fall",
    "parameters": {
      "h0": 100,
      "friction": true,
      "k": 0.1
    }
  }'
```

## 📚 Exemples de simulations

### Physique

```json
{
  "prompt": "Mouvement de projectile",
  "domain": "physics",
  "simulation_type": "projectile",
  "parameters": {"v0": 50, "angle": 45}
}
```

### Chimie

```json
{
  "prompt": "Molécule de benzène",
  "domain": "chemistry",
  "simulation_type": "benzene",
  "parameters": {}
}
```

### Biologie

```json
{
  "prompt": "Double hélice ADN",
  "domain": "biology",
  "simulation_type": "dna",
  "parameters": {"turns": 3}
}
```

### Mathématiques

```json
{
  "prompt": "Surface sinusoïdale",
  "domain": "math",
  "simulation_type": "surface",
  "parameters": {"function": "sin"}
}
```

## 📁 Structure du projet

```
.
├── main.py                 # Application FastAPI principale
├── video_renderer.py       # Module de rendu vidéo 3D
├── requirements.txt        # Dépendances Python
├── README.md              # Documentation
├── simulations/           # Modules de simulation
│   ├── __init__.py
│   ├── physics.py         # Simulations physiques
│   ├── chemistry.py       # Simulations chimiques
│   ├── biology.py         # Simulations biologiques
│   └── math_sim.py        # Simulations mathématiques
├── templates/             # Templates HTML
│   └── index.html
├── static/                # Fichiers statiques
│   ├── styles.css
│   └── app.js
└── videos/                # Vidéos générées (créé automatiquement)
```

## 🔧 Déploiement sur Replit

L'application est configurée pour fonctionner sur Replit :

1. Les dépendances sont automatiquement installées
2. Le workflow FastAPI démarre le serveur sur le port 5000
3. L'interface web est accessible via l'URL Replit

## 📊 Routes API

- `GET /` : Interface web
- `POST /simulate` : Générer une simulation
- `GET /examples` : Obtenir des exemples
- `GET /health` : Vérifier l'état de l'API
- `GET /docs` : Documentation Swagger interactive

## 🎓 Précision scientifique

Toutes les simulations sont basées sur des modèles scientifiques précis :

- **Physique** : Équations différentielles résolues avec SciPy
- **Chimie** : Géométries moléculaires VSEPR correctes
- **Biologie** : Paramètres structuraux réalistes (rayons, distances)
- **Mathématiques** : Fonctions et surfaces paramétriques exactes

## 🤝 Contribution

Les contributions sont les bienvenues ! Domaines d'amélioration :

- Ajouter plus de types de simulations
- Améliorer la qualité des rendus vidéo
- Optimiser les performances
- Ajouter des tests unitaires

## 📝 Licence

Projet éducatif et scientifique.

## 👨‍💻 Auteur

Développé avec ❤️ pour l'éducation scientifique.
