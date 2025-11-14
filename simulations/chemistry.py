"""
Module de simulation chimique 3D
Génère des structures moléculaires et réactions chimiques réalistes
"""

import numpy as np
from typing import Dict, List, Tuple


class ChemistrySimulator:
    """Simulateur de chimie moléculaire 3D"""
    
    def __init__(self):
        # Rayons atomiques de Van der Waals (pm)
        self.atomic_radii = {
            'H': 120, 'C': 170, 'N': 155, 'O': 152,
            'S': 180, 'P': 180, 'Cl': 175, 'F': 147
        }
        
        # Couleurs CPK standard pour les atomes
        self.atomic_colors = {
            'H': '#FFFFFF', 'C': '#909090', 'N': '#3050F8',
            'O': '#FF0D0D', 'S': '#FFFF30', 'P': '#FF8000',
            'Cl': '#1FF01F', 'F': '#90E050'
        }
    
    def water_molecule(self) -> Dict:
        """
        Génère la structure 3D de la molécule d'eau (H₂O)
        
        Returns:
            Dictionnaire avec positions atomiques et liaisons
        """
        # Géométrie angulaire de H₂O (angle ~104.5°)
        angle = np.radians(104.5)
        bond_length = 0.96  # Angströms
        
        atoms = [
            {'element': 'O', 'position': [0, 0, 0]},
            {'element': 'H', 'position': [bond_length * np.cos(angle/2), 
                                          bond_length * np.sin(angle/2), 0]},
            {'element': 'H', 'position': [bond_length * np.cos(angle/2),
                                          -bond_length * np.sin(angle/2), 0]}
        ]
        
        bonds = [[0, 1], [0, 2]]
        
        return {
            'atoms': atoms,
            'bonds': bonds,
            'formula': 'H₂O',
            'name': 'Eau',
            'title': 'Molécule d\'eau (H₂O)',
            'bond_type': 'covalente polaire'
        }
    
    def methane_molecule(self) -> Dict:
        """
        Génère la structure 3D du méthane (CH₄) - tétraédrique
        
        Returns:
            Dictionnaire avec positions atomiques
        """
        # Géométrie tétraédrique
        bond_length = 1.09  # Angströms
        
        # Coordonnées tétraédriques
        tetrahedral = [
            [1, 1, 1],
            [1, -1, -1],
            [-1, 1, -1],
            [-1, -1, 1]
        ]
        
        atoms = [{'element': 'C', 'position': [0, 0, 0]}]
        
        for coord in tetrahedral:
            normalized = np.array(coord) / np.linalg.norm(coord)
            position = (bond_length * normalized).tolist()
            atoms.append({'element': 'H', 'position': position})
        
        bonds = [[0, i] for i in range(1, 5)]
        
        return {
            'atoms': atoms,
            'bonds': bonds,
            'formula': 'CH₄',
            'name': 'Méthane',
            'title': 'Molécule de méthane (CH₄)',
            'geometry': 'tétraédrique',
            'bond_angle': '109.5°'
        }
    
    def benzene_molecule(self) -> Dict:
        """
        Génère la structure 3D du benzène (C₆H₆) - hexagonale planaire
        
        Returns:
            Dictionnaire avec positions atomiques
        """
        # Anneau hexagonal de carbones
        bond_length = 1.40  # Angströms (liaison aromatique)
        
        atoms = []
        bonds = []
        
        # 6 carbones en hexagone
        for i in range(6):
            angle = i * np.pi / 3
            x = bond_length * np.cos(angle)
            y = bond_length * np.sin(angle)
            atoms.append({'element': 'C', 'position': [x, y, 0]})
        
        # Liaisons C-C
        for i in range(6):
            bonds.append([i, (i + 1) % 6])
        
        # Hydrogènes attachés
        h_bond_length = 1.08  # Angströms
        for i in range(6):
            angle = i * np.pi / 3
            x = (bond_length + h_bond_length) * np.cos(angle)
            y = (bond_length + h_bond_length) * np.sin(angle)
            atoms.append({'element': 'H', 'position': [x, y, 0]})
            bonds.append([i, 6 + i])
        
        return {
            'atoms': atoms,
            'bonds': bonds,
            'formula': 'C₆H₆',
            'name': 'Benzène',
            'title': 'Molécule de benzène (C₆H₆)',
            'geometry': 'hexagonale planaire',
            'aromaticity': True
        }
    
    def reaction_profile(self, Ea: float = 50.0, delta_H: float = -30.0) -> Dict:
        """
        Génère un diagramme d'énergie de réaction
        
        Args:
            Ea: énergie d'activation (kJ/mol)
            delta_H: variation d'enthalpie (kJ/mol)
            
        Returns:
            Dictionnaire avec profil énergétique
        """
        # Coordonnée de réaction
        x = np.linspace(0, 1, 100)
        
        # Profil énergétique réaliste avec transition state
        # Réactifs à E=0, état de transition à E=Ea (x=0.5), produits à E=delta_H
        reactants_zone = x < 0.5
        products_zone = x >= 0.5
        
        energy = np.zeros_like(x)
        # Première moitié: réactifs -> transition state
        energy[reactants_zone] = Ea * (1 - np.cos(2 * np.pi * x[reactants_zone])) / 2
        # Deuxième moitié: transition state -> produits
        energy[products_zone] = delta_H + (Ea - delta_H) * (1 + np.cos(2 * np.pi * (x[products_zone] - 0.5))) / 2
        
        return {
            'reaction_coordinate': x.tolist(),
            'energy': energy.tolist(),
            'Ea': Ea,
            'delta_H': delta_H,
            'title': 'Profil énergétique de réaction',
            'xlabel': 'Coordonnée de réaction',
            'ylabel': 'Énergie (kJ/mol)',
            'exothermic': delta_H < 0
        }
