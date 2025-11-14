"""
Module de simulation physique de haute qualité
Génère des simulations scientifiques réalistes pour la physique classique et moderne
"""

import numpy as np
from typing import Dict, List, Tuple, Optional
from scipy.integrate import odeint


class PhysicsSimulator:
    """Simulateur physique avec précision scientifique"""
    
    def __init__(self):
        self.g = 9.81  # accélération gravitationnelle (m/s²)
        self.time_steps = 100
        
    def free_fall(self, h0: float = 100.0, v0: float = 0.0, 
                  friction: bool = False, k: float = 0.1) -> Dict:
        """
        Simulation de chute libre avec ou sans frottement de l'air
        
        Args:
            h0: hauteur initiale (m)
            v0: vitesse initiale (m/s)
            friction: activer le frottement de l'air
            k: coefficient de frottement
            
        Returns:
            Dictionnaire avec les trajectoires temporelles
        """
        t = np.linspace(0, np.sqrt(2 * h0 / self.g), self.time_steps)
        
        if not friction:
            # Chute libre sans frottement
            y = h0 + v0 * t - 0.5 * self.g * t**2
            v = v0 - self.g * t
        else:
            # Chute avec frottement de l'air (drag linéaire)
            def deriv(state, t):
                y, v = state
                dydt = v
                # Force de traînée proportionnelle à v: F_drag = -k*v
                # Quand v<0 (chute), -k*v est positif et réduit l'accélération
                # Vitesse terminale: -g - k*v_term = 0 => v_term = -g/k
                dvdt = -self.g - k * v
                return [dydt, dvdt]
            
            # Intégrer jusqu'à ce que l'objet touche le sol
            # Estimer le temps nécessaire en incluant la vitesse terminale
            v_terminal = abs(self.g / k) if k > 0 else 1000
            t_max = h0 / v_terminal + 20  # temps estimé + marge
            t_candidate = np.linspace(0, t_max, self.time_steps * 3)
            
            sol = odeint(deriv, [h0, v0], t_candidate)
            y_candidate = sol[:, 0]
            v_candidate = sol[:, 1]
            
            # Trouver quand l'objet touche le sol
            ground_indices = np.where(y_candidate <= 0)[0]
            if len(ground_indices) > 0:
                # Garder jusqu'au premier contact au sol
                end_idx = min(ground_indices[0] + 1, len(t_candidate) - 1)
                t = t_candidate[:end_idx+1]
                y = y_candidate[:end_idx+1]
                v = v_candidate[:end_idx+1]
            else:
                # Si pas encore au sol, utiliser toute la simulation
                t = t_candidate
                y = y_candidate
                v = v_candidate
        
        # Arrêter quand l'objet touche le sol (détection précise)
        ground_hit = np.where(y <= 0)[0]
        if len(ground_hit) > 0:
            stop_idx = ground_hit[0]
            t = t[:stop_idx+1]
            y = y[:stop_idx+1]
            v = v[:stop_idx+1]
            y[-1] = 0.0
            v[-1] = 0.0
        
        return {
            'time': t.tolist(),
            'position': y.tolist(),
            'velocity': v.tolist(),
            'title': f"Chute libre {'avec' if friction else 'sans'} frottement",
            'xlabel': 'Temps (s)',
            'ylabel': 'Hauteur (m)'
        }
    
    def projectile_motion(self, v0: float = 50.0, angle: float = 45.0,
                         h0: float = 0.0) -> Dict:
        """
        Simulation du mouvement de projectile 2D
        
        Args:
            v0: vitesse initiale (m/s)
            angle: angle de lancement (degrés)
            h0: hauteur initiale (m)
            
        Returns:
            Dictionnaire avec trajectoire 2D
        """
        angle_rad = np.radians(angle)
        v0x = v0 * np.cos(angle_rad)
        v0y = v0 * np.sin(angle_rad)
        
        # Temps de vol
        t_flight = (v0y + np.sqrt(v0y**2 + 2 * self.g * h0)) / self.g
        t = np.linspace(0, t_flight, self.time_steps)
        
        x = v0x * t
        y = h0 + v0y * t - 0.5 * self.g * t**2
        
        return {
            'x': x.tolist(),
            'y': y.tolist(),
            'time': t.tolist(),
            'title': f"Trajectoire de projectile (v₀={v0}m/s, θ={angle}°)",
            'xlabel': 'Distance (m)',
            'ylabel': 'Hauteur (m)'
        }
    
    def elastic_collision(self, m1: float = 1.0, m2: float = 1.0,
                         v1: float = 10.0, v2: float = 0.0) -> Dict:
        """
        Simulation de collision élastique entre deux objets
        
        Args:
            m1, m2: masses des objets (kg)
            v1, v2: vitesses initiales (m/s)
            
        Returns:
            Dictionnaire avec vitesses finales et conservation d'énergie
        """
        # Formules de collision élastique
        v1_final = ((m1 - m2) * v1 + 2 * m2 * v2) / (m1 + m2)
        v2_final = ((m2 - m1) * v2 + 2 * m1 * v1) / (m1 + m2)
        
        # Énergies
        KE_initial = 0.5 * m1 * v1**2 + 0.5 * m2 * v2**2
        KE_final = 0.5 * m1 * v1_final**2 + 0.5 * m2 * v2_final**2
        
        # Animation temporelle
        t = np.linspace(0, 2, self.time_steps)
        t_collision = 1.0
        
        x1 = np.where(t < t_collision, v1 * t, v1 * t_collision + v1_final * (t - t_collision))
        x2 = np.where(t < t_collision, 10 + v2 * t, 10 + v2 * t_collision + v2_final * (t - t_collision))
        
        return {
            'time': t.tolist(),
            'x1': x1.tolist(),
            'x2': x2.tolist(),
            'v1_initial': v1,
            'v2_initial': v2,
            'v1_final': v1_final,
            'v2_final': v2_final,
            'KE_initial': KE_initial,
            'KE_final': KE_final,
            'title': 'Collision élastique',
            'conservation': abs(KE_final - KE_initial) < 1e-10
        }
    
    def planetary_orbit(self, a: float = 1.0, e: float = 0.0) -> Dict:
        """
        Simulation d'orbite planétaire (elliptique)
        
        Args:
            a: demi-grand axe (UA)
            e: excentricité (0 = cercle, <1 = ellipse)
            
        Returns:
            Dictionnaire avec coordonnées orbitales
        """
        theta = np.linspace(0, 2 * np.pi, self.time_steps)
        
        # Équation polaire de l'ellipse
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        
        return {
            'x': x.tolist(),
            'y': y.tolist(),
            'theta': theta.tolist(),
            'r': r.tolist(),
            'title': f"Orbite planétaire (a={a}UA, e={e})",
            'xlabel': 'x (UA)',
            'ylabel': 'y (UA)'
        }
    
    def simple_harmonic_motion(self, A: float = 1.0, omega: float = 2.0,
                               phi: float = 0.0) -> Dict:
        """
        Simulation d'oscillateur harmonique simple
        
        Args:
            A: amplitude (m)
            omega: pulsation (rad/s)
            phi: phase initiale (rad)
            
        Returns:
            Dictionnaire avec position, vitesse, accélération
        """
        t = np.linspace(0, 4 * np.pi / omega, self.time_steps)
        
        x = A * np.cos(omega * t + phi)
        v = -A * omega * np.sin(omega * t + phi)
        a = -A * omega**2 * np.cos(omega * t + phi)
        
        return {
            'time': t.tolist(),
            'position': x.tolist(),
            'velocity': v.tolist(),
            'acceleration': a.tolist(),
            'title': 'Oscillateur harmonique simple',
            'xlabel': 'Temps (s)',
            'ylabel': 'Position (m)'
        }
