"""
ScienceLab 3D - Scientific Simulation Engine
Package d'initialisation pour les modules de simulation scientifique
"""

from .physics import PhysicsSimulator
from .chemistry import ChemistrySimulator
from .biology import BiologySimulator
from .math_sim import MathSimulator

__all__ = [
    'PhysicsSimulator',
    'ChemistrySimulator',
    'BiologySimulator',
    'MathSimulator'
]
