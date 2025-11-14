"""
Module de simulation biologique 3D
Génère des structures biologiques réalistes (ADN, protéines, cellules)
"""

import numpy as np
from typing import Dict, List, Tuple


class BiologySimulator:
    """Simulateur de structures biologiques 3D"""
    
    def __init__(self):
        # Paramètres de la double hélice d'ADN
        self.dna_radius = 1.0  # nm
        self.dna_pitch = 3.4   # nm (hauteur par tour)
        self.bp_rise = 0.34    # nm (distance entre paires de bases)
    
    def dna_double_helix(self, turns: int = 3) -> Dict:
        """
        Génère la structure 3D de la double hélice d'ADN
        
        Args:
            turns: nombre de tours d'hélice
            
        Returns:
            Dictionnaire avec coordonnées de l'hélice
        """
        # Nombre de points
        n_points = turns * 10
        t = np.linspace(0, turns * 2 * np.pi, n_points)
        
        # Première hélice (brin sens)
        x1 = self.dna_radius * np.cos(t)
        y1 = self.dna_radius * np.sin(t)
        z1 = self.dna_pitch * t / (2 * np.pi)
        
        # Deuxième hélice (brin antisens) - décalée de 180°
        x2 = self.dna_radius * np.cos(t + np.pi)
        y2 = self.dna_radius * np.sin(t + np.pi)
        z2 = z1
        
        # Positions des paires de bases (barreaux)
        base_pairs = []
        for i in range(0, n_points, 2):
            base_pairs.append({
                'start': [x1[i], y1[i], z1[i]],
                'end': [x2[i], y2[i], z2[i]]
            })
        
        return {
            'helix1': {
                'x': x1.tolist(),
                'y': y1.tolist(),
                'z': z1.tolist()
            },
            'helix2': {
                'x': x2.tolist(),
                'y': y2.tolist(),
                'z': z2.tolist()
            },
            'base_pairs': base_pairs,
            'title': 'Double hélice d\'ADN',
            'turns': turns,
            'total_height': turns * self.dna_pitch
        }
    
    def cell_membrane(self, radius: float = 10.0) -> Dict:
        """
        Génère un modèle de membrane cellulaire (bicouche lipidique)
        
        Args:
            radius: rayon de la cellule (μm)
            
        Returns:
            Dictionnaire avec structure membranaire
        """
        # Sphère pour la membrane
        u = np.linspace(0, 2 * np.pi, 50)
        v = np.linspace(0, np.pi, 50)
        
        x_outer = radius * np.outer(np.cos(u), np.sin(v))
        y_outer = radius * np.outer(np.sin(u), np.sin(v))
        z_outer = radius * np.outer(np.ones(np.size(u)), np.cos(v))
        
        # Couche interne (légèrement plus petite)
        inner_radius = radius * 0.95
        x_inner = inner_radius * np.outer(np.cos(u), np.sin(v))
        y_inner = inner_radius * np.outer(np.sin(u), np.sin(v))
        z_inner = inner_radius * np.outer(np.ones(np.size(u)), np.cos(v))
        
        return {
            'outer_layer': {
                'x': x_outer.tolist(),
                'y': y_outer.tolist(),
                'z': z_outer.tolist()
            },
            'inner_layer': {
                'x': x_inner.tolist(),
                'y': y_inner.tolist(),
                'z': z_inner.tolist()
            },
            'radius': radius,
            'title': 'Membrane cellulaire (bicouche lipidique)',
            'thickness': radius - inner_radius
        }
    
    def protein_alpha_helix(self, n_residues: int = 20) -> Dict:
        """
        Génère une structure d'hélice alpha (structure secondaire de protéine)
        
        Args:
            n_residues: nombre de résidus d'acides aminés
            
        Returns:
            Dictionnaire avec coordonnées de l'hélice
        """
        # Paramètres de l'hélice alpha
        radius = 0.23  # nm
        pitch = 0.54   # nm (montée par résidu)
        
        t = np.linspace(0, n_residues, n_residues * 10)
        
        # Hélice alpha droite
        x = radius * np.cos(2 * np.pi * t / 3.6)  # 3.6 résidus par tour
        y = radius * np.sin(2 * np.pi * t / 3.6)
        z = pitch * t
        
        # Positions des carbones alpha
        ca_indices = np.arange(0, len(t), 10)
        ca_positions = [[x[i], y[i], z[i]] for i in ca_indices]
        
        return {
            'backbone': {
                'x': x.tolist(),
                'y': y.tolist(),
                'z': z.tolist()
            },
            'ca_atoms': ca_positions,
            'n_residues': n_residues,
            'title': 'Hélice alpha (structure protéique)',
            'total_length': pitch * n_residues
        }
    
    def mitosis_phases(self) -> Dict:
        """
        Génère des données pour visualiser les phases de la mitose
        
        Returns:
            Dictionnaire avec informations sur chaque phase
        """
        phases = [
            {
                'name': 'Prophase',
                'duration': 30,
                'description': 'Condensation des chromosomes',
                'chromosomes_visible': True,
                'nuclear_envelope': False
            },
            {
                'name': 'Métaphase',
                'duration': 20,
                'description': 'Alignement des chromosomes à l\'équateur',
                'chromosomes_aligned': True,
                'spindle_formed': True
            },
            {
                'name': 'Anaphase',
                'duration': 10,
                'description': 'Séparation des chromatides sœurs',
                'chromatids_separating': True,
                'cell_elongating': True
            },
            {
                'name': 'Télophase',
                'duration': 20,
                'description': 'Formation de deux noyaux',
                'nuclear_envelope': True,
                'chromosomes_decondensing': True
            }
        ]
        
        return {
            'phases': phases,
            'total_duration': sum(p['duration'] for p in phases),
            'title': 'Phases de la mitose',
            'cell_cycle_stage': 'phase M'
        }
