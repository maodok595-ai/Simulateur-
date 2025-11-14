const simulationTypes = {
    physics: [
        { value: 'free_fall', label: 'Chute libre', params: ['h0', 'v0', 'friction', 'k'] },
        { value: 'projectile', label: 'Mouvement de projectile', params: ['v0', 'angle', 'h0'] },
        { value: 'collision', label: 'Collision élastique', params: ['m1', 'm2', 'v1', 'v2'] },
        { value: 'orbit', label: 'Orbite planétaire', params: ['a', 'e'] },
        { value: 'harmonic', label: 'Oscillateur harmonique', params: ['A', 'omega', 'phi'] }
    ],
    chemistry: [
        { value: 'water', label: 'Molécule d\'eau (H₂O)', params: [] },
        { value: 'methane', label: 'Méthane (CH₄)', params: [] },
        { value: 'benzene', label: 'Benzène (C₆H₆)', params: [] },
        { value: 'reaction', label: 'Profil de réaction', params: ['Ea', 'delta_H'] }
    ],
    biology: [
        { value: 'dna', label: 'Double hélice ADN', params: ['turns'] },
        { value: 'membrane', label: 'Membrane cellulaire', params: ['radius'] },
        { value: 'protein', label: 'Hélice alpha (protéine)', params: ['n_residues'] }
    ],
    math: [
        { value: 'surface', label: 'Surface 3D', params: ['function'] },
        { value: 'curve', label: 'Courbe paramétrique 3D', params: ['curve_type'] },
        { value: 'sphere', label: 'Sphère', params: ['radius'] },
        { value: 'torus', label: 'Tore', params: ['R', 'r'] }
    ]
};

const paramDefaults = {
    h0: 100, v0: 50, friction: false, k: 0.1, angle: 45,
    m1: 1, m2: 1, v1: 10, v2: 0,
    a: 1.5, e: 0.4,
    A: 1, omega: 2, phi: 0,
    Ea: 50, delta_H: -30,
    turns: 3, radius: 10, n_residues: 20,
    function: 'sin', curve_type: 'helix', R: 3, r: 1
};

const domainSelect = document.getElementById('domain');
const simTypeSelect = document.getElementById('simType');
const promptInput = document.getElementById('prompt');
const parametersDiv = document.getElementById('parametersDiv');
const form = document.getElementById('simulationForm');
const loading = document.getElementById('loading');
const results = document.getElementById('results');
const noResults = document.getElementById('noResults');
const examplesDiv = document.getElementById('examples');

function updateSimulationTypes() {
    const domain = domainSelect.value;
    const types = simulationTypes[domain] || [];
    
    simTypeSelect.innerHTML = '';
    types.forEach(type => {
        const option = document.createElement('option');
        option.value = type.value;
        option.textContent = type.label;
        simTypeSelect.appendChild(option);
    });
    
    updateParameters();
}

function updateParameters() {
    const domain = domainSelect.value;
    const simType = simTypeSelect.value;
    const typeConfig = simulationTypes[domain]?.find(t => t.value === simType);
    
    if (!typeConfig || typeConfig.params.length === 0) {
        parametersDiv.innerHTML = '<p class="text-sm text-gray-500">Aucun paramètre requis</p>';
        return;
    }
    
    let html = '<label class="block text-sm font-semibold text-gray-700 mb-2">Paramètres</label>';
    typeConfig.params.forEach(param => {
        const defaultValue = paramDefaults[param] || '';
        const inputType = typeof defaultValue === 'boolean' ? 'checkbox' : 'text';
        
        html += `
            <div class="flex items-center space-x-3">
                <label class="text-sm text-gray-600 w-24">${param}:</label>
                <input type="${inputType}" 
                       id="param_${param}" 
                       name="${param}"
                       ${inputType === 'checkbox' ? (defaultValue ? 'checked' : '') : `value="${defaultValue}"`}
                       class="flex-1 px-3 py-2 border border-gray-300 rounded focus:border-indigo-500 focus:outline-none">
            </div>
        `;
    });
    
    parametersDiv.innerHTML = html;
}

async function loadExamples() {
    try {
        const response = await fetch('/examples');
        const examples = await response.json();
        
        let html = '';
        Object.keys(examples).forEach(domain => {
            examples[domain].forEach(ex => {
                html += `
                    <div class="example-card bg-gradient-to-br from-indigo-50 to-blue-50 p-4 rounded-lg shadow cursor-pointer border-2 border-transparent hover:border-indigo-400"
                         onclick='loadExample(${JSON.stringify(ex.request)})'>
                        <p class="font-semibold text-sm text-indigo-900">${ex.name}</p>
                        <p class="text-xs text-gray-600 mt-1">${ex.request.domain}</p>
                    </div>
                `;
            });
        });
        
        examplesDiv.innerHTML = html;
    } catch (error) {
        console.error('Erreur chargement exemples:', error);
    }
}

function loadExample(exampleRequest) {
    domainSelect.value = exampleRequest.domain;
    updateSimulationTypes();
    simTypeSelect.value = exampleRequest.simulation_type;
    promptInput.value = exampleRequest.prompt;
    updateParameters();
    
    Object.keys(exampleRequest.parameters).forEach(key => {
        const input = document.getElementById(`param_${key}`);
        if (input) {
            if (input.type === 'checkbox') {
                input.checked = exampleRequest.parameters[key];
            } else {
                input.value = exampleRequest.parameters[key];
            }
        }
    });
}

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const domain = domainSelect.value;
    const simType = simTypeSelect.value;
    const prompt = promptInput.value || `Simulation ${domain} - ${simType}`;
    
    const parameters = {};
    const typeConfig = simulationTypes[domain]?.find(t => t.value === simType);
    if (typeConfig) {
        typeConfig.params.forEach(param => {
            const input = document.getElementById(`param_${param}`);
            if (input) {
                if (input.type === 'checkbox') {
                    parameters[param] = input.checked;
                } else {
                    const value = input.value;
                    parameters[param] = isNaN(value) ? value : parseFloat(value);
                }
            }
        });
    }
    
    loading.classList.remove('hidden');
    results.classList.add('hidden');
    noResults.classList.add('hidden');
    
    try {
        const response = await fetch('/simulate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                prompt: prompt,
                domain: domain,
                simulation_type: simType,
                parameters: parameters
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('videoPlayer').src = data.video_url;
            
            // Configurer le lien de téléchargement avec nom de fichier descriptif
            const downloadLink = document.getElementById('downloadLink');
            downloadLink.href = data.video_url;
            const filename = `sciencelab_${domain}_${simType}_${Date.now()}.mp4`;
            downloadLink.setAttribute('download', filename);
            
            document.getElementById('explanation').textContent = data.explanation || 'Simulation générée avec succès.';
            document.getElementById('jsonData').textContent = JSON.stringify(data.data, null, 2);
            
            results.classList.remove('hidden');
            noResults.classList.add('hidden');
        } else {
            alert('Erreur: ' + (data.error || 'Échec de la simulation'));
        }
    } catch (error) {
        alert('Erreur réseau: ' + error.message);
    } finally {
        loading.classList.add('hidden');
    }
});

domainSelect.addEventListener('change', updateSimulationTypes);
simTypeSelect.addEventListener('change', updateParameters);

updateSimulationTypes();
loadExamples();
