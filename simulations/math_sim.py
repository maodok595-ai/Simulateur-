"""
Module de simulation mathématique 3D
Génère des visualisations 3D de fonctions, surfaces et objets mathématiques
"""

import numpy as np
from typing import Dict, List, Tuple, Callable


class MathSimulator:
    """Simulateur de fonctions et surfaces mathématiques 3D"""
    
    def __init__(self):
        self.resolution = 50
    
    def surface_plot(self, function: str = "sin", 
                    x_range: Tuple[float, float] = (-5, 5),
                    y_range: Tuple[float, float] = (-5, 5)) -> Dict:
        """
        Génère une surface 3D à partir d'une fonction mathématique
        
        Args:
            function: type de fonction ("sin", "cos", "gaussian", "saddle", "paraboloid")
            x_range: intervalle pour x
            y_range: intervalle pour y
            
        Returns:
            Dictionnaire avec coordonnées de la surface
        """
        x = np.linspace(x_range[0], x_range[1], self.resolution)
        y = np.linspace(y_range[0], y_range[1], self.resolution)
        X, Y = np.meshgrid(x, y)
        
        # Calcul de Z selon la fonction choisie
        if function == "sin":
            Z = np.sin(np.sqrt(X**2 + Y**2))
            title = "z = sin(√(x² + y²))"
        elif function == "cos":
            Z = np.cos(X) * np.cos(Y)
            title = "z = cos(x) × cos(y)"
        elif function == "gaussian":
            Z = np.exp(-(X**2 + Y**2) / 10)
            title = "z = e^(-(x² + y²)/10)"
        elif function == "saddle":
            Z = X**2 - Y**2
            title = "z = x² - y²"
        elif function == "paraboloid":
            Z = X**2 + Y**2
            title = "z = x² + y²"
        else:
            Z = np.sin(X) * np.cos(Y)
            title = "z = sin(x) × cos(y)"
        
        return {
            'X': X.tolist(),
            'Y': Y.tolist(),
            'Z': Z.tolist(),
            'title': title,
            'function': function,
            'x_range': x_range,
            'y_range': y_range
        }
    
    def parametric_curve_3d(self, curve_type: str = "helix") -> Dict:
        """
        Génère une courbe paramétrique 3D
        
        Args:
            curve_type: type de courbe ("helix", "torus_knot", "spiral")
            
        Returns:
            Dictionnaire avec points de la courbe
        """
        t = np.linspace(0, 4 * np.pi, 500)
        
        if curve_type == "helix":
            x = np.cos(t)
            y = np.sin(t)
            z = t / 2
            title = "Hélice circulaire"
        elif curve_type == "torus_knot":
            p, q = 2, 3  # nœud torique (2,3)
            r = 2 + np.cos(q * t)
            x = r * np.cos(p * t)
            y = r * np.sin(p * t)
            z = np.sin(q * t)
            title = "Nœud torique (2,3)"
        elif curve_type == "spiral":
            x = t * np.cos(t) / 10
            y = t * np.sin(t) / 10
            z = t / 5
            title = "Spirale conique"
        else:
            x = np.cos(t)
            y = np.sin(t)
            z = np.sin(2 * t)
            title = "Courbe de Lissajous 3D"
        
        return {
            'x': x.tolist(),
            'y': y.tolist(),
            'z': z.tolist(),
            'title': title,
            'curve_type': curve_type
        }
    
    def fractals_mandelbrot_slice(self, max_iter: int = 50) -> Dict:
        """
        Génère une coupe 2D de l'ensemble de Mandelbrot
        
        Args:
            max_iter: nombre maximum d'itérations
            
        Returns:
            Dictionnaire avec valeurs de l'ensemble
        """
        x = np.linspace(-2.5, 1.0, 400)
        y = np.linspace(-1.25, 1.25, 400)
        X, Y = np.meshgrid(x, y)
        C = X + 1j * Y
        
        Z = np.zeros_like(C)
        M = np.zeros(C.shape)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            Z[mask] = Z[mask]**2 + C[mask]
            M[mask] = i
        
        return {
            'X': X.tolist(),
            'Y': Y.tolist(),
            'M': M.tolist(),
            'title': 'Ensemble de Mandelbrot',
            'max_iterations': max_iter
        }
    
    def sphere(self, radius: float = 1.0) -> Dict:
        """
        Génère une sphère 3D
        
        Args:
            radius: rayon de la sphère
            
        Returns:
            Dictionnaire avec coordonnées sphériques
        """
        u = np.linspace(0, 2 * np.pi, 50)
        v = np.linspace(0, np.pi, 50)
        
        x = radius * np.outer(np.cos(u), np.sin(v))
        y = radius * np.outer(np.sin(u), np.sin(v))
        z = radius * np.outer(np.ones(np.size(u)), np.cos(v))
        
        return {
            'x': x.tolist(),
            'y': y.tolist(),
            'z': z.tolist(),
            'radius': radius,
            'title': f'Sphère (r={radius})',
            'volume': (4/3) * np.pi * radius**3,
            'surface_area': 4 * np.pi * radius**2
        }
    
    def torus(self, R: float = 3.0, r: float = 1.0) -> Dict:
        """
        Génère un tore 3D
        
        Args:
            R: rayon majeur
            r: rayon mineur
            
        Returns:
            Dictionnaire avec coordonnées du tore
        """
        u = np.linspace(0, 2 * np.pi, 50)
        v = np.linspace(0, 2 * np.pi, 50)
        U, V = np.meshgrid(u, v)
        
        x = (R + r * np.cos(V)) * np.cos(U)
        y = (R + r * np.cos(V)) * np.sin(U)
        z = r * np.sin(V)
        
        return {
            'x': x.tolist(),
            'y': y.tolist(),
            'z': z.tolist(),
            'R': R,
            'r': r,
            'title': f'Tore (R={R}, r={r})',
            'volume': 2 * np.pi**2 * R * r**2
        }
    
    def vector_field(self, field_type: str = "radial") -> Dict:
        """
        Génère un champ vectoriel 2D
        
        Args:
            field_type: type de champ ("radial", "rotational", "saddle")
            
        Returns:
            Dictionnaire avec vecteurs du champ
        """
        x = np.linspace(-3, 3, 15)
        y = np.linspace(-3, 3, 15)
        X, Y = np.meshgrid(x, y)
        
        if field_type == "radial":
            U = X
            V = Y
            title = "Champ radial"
        elif field_type == "rotational":
            U = -Y
            V = X
            title = "Champ rotationnel"
        elif field_type == "saddle":
            U = X
            V = -Y
            title = "Point de selle"
        else:
            U = np.sin(X)
            V = np.cos(Y)
            title = "Champ sinusoïdal"
        
        return {
            'X': X.tolist(),
            'Y': Y.tolist(),
            'U': U.tolist(),
            'V': V.tolist(),
            'title': title,
            'field_type': field_type
        }
