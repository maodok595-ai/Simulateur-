"""
Module de rendu vidéo 3D scientifique de haute qualité
Utilise Matplotlib pour générer des animations MP4 professionnelles
"""

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
from typing import Dict, Any
import os
from datetime import datetime


class VideoRenderer:
    """Générateur de vidéos 3D scientifiques haute qualité"""
    
    def __init__(self, output_dir: str = "videos"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        # Configuration haute qualité
        self.dpi = 150
        self.fps = 30
        self.duration = 5  # secondes
        
    def generate_filename(self, simulation_type: str) -> str:
        """Génère un nom de fichier unique avec timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{simulation_type}_{timestamp}.mp4"
        return os.path.join(self.output_dir, filename)
    
    def render_physics_2d(self, data: Dict[str, Any], sim_type: str) -> str:
        """
        Rend une animation physique 2D
        
        Args:
            data: données de simulation
            sim_type: type de simulation
            
        Returns:
            Chemin du fichier vidéo généré
        """
        output_file = self.generate_filename(f"physics_{sim_type}")
        
        fig, ax = plt.subplots(figsize=(12, 8))
        fig.patch.set_facecolor('white')
        
        frames = self.fps * self.duration
        
        if 'x' in data and 'y' in data:
            # Animation de trajectoire 2D
            x_data = data['x']
            y_data = data['y']
            line, = ax.plot([], [], 'b-', linewidth=2, label='Trajectoire')
            point, = ax.plot([], [], 'ro', markersize=10, label='Position')
            
            ax.set_xlim(min(x_data) * 1.1, max(x_data) * 1.1)
            ax.set_ylim(0, max(y_data) * 1.1)
            ax.set_xlabel(data.get('xlabel', 'x'), fontsize=14)
            ax.set_ylabel(data.get('ylabel', 'y'), fontsize=14)
            ax.set_title(data.get('title', 'Simulation Physique'), fontsize=16, fontweight='bold')
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=12)
            
            def animate(frame):
                idx = int(frame * len(x_data) / frames)
                if idx >= len(x_data):
                    idx = len(x_data) - 1
                line.set_data(x_data[:idx], y_data[:idx])
                point.set_data([x_data[idx]], [y_data[idx]])
                return line, point
                
        else:
            # Animation temporelle 1D
            time = data.get('time', [])
            position = data.get('position', [])
            
            line, = ax.plot([], [], 'b-', linewidth=2)
            ax.set_xlim(0, max(time))
            ax.set_ylim(min(position) * 1.1, max(position) * 1.1)
            ax.set_xlabel(data.get('xlabel', 'Temps (s)'), fontsize=14)
            ax.set_ylabel(data.get('ylabel', 'Position'), fontsize=14)
            ax.set_title(data.get('title', 'Simulation'), fontsize=16, fontweight='bold')
            ax.grid(True, alpha=0.3)
            
            def animate(frame):
                idx = int(frame * len(time) / frames)
                if idx >= len(time):
                    idx = len(time) - 1
                line.set_data(time[:idx], position[:idx])
                return line,
        
        anim = FuncAnimation(fig, animate, frames=frames, interval=1000/self.fps, blit=True)
        
        writer = FFMpegWriter(fps=self.fps, bitrate=3000)
        anim.save(output_file, writer=writer, dpi=self.dpi)
        plt.close(fig)
        
        return output_file
    
    def render_3d_surface(self, data: Dict[str, Any]) -> str:
        """
        Rend une surface 3D mathématique avec rotation
        
        Args:
            data: données de surface 3D
            
        Returns:
            Chemin du fichier vidéo généré
        """
        output_file = self.generate_filename("math_surface_3d")
        
        fig = plt.figure(figsize=(12, 9))
        ax = fig.add_subplot(111, projection='3d')
        fig.patch.set_facecolor('white')
        
        X = np.array(data['X'])
        Y = np.array(data['Y'])
        Z = np.array(data['Z'])
        
        frames = self.fps * self.duration
        
        def animate(frame):
            ax.clear()
            angle = frame * 360 / frames
            ax.view_init(elev=20, azim=angle)
            
            surf = ax.plot_surface(X, Y, Z, cmap='viridis', 
                                  edgecolor='none', alpha=0.9)
            
            ax.set_xlabel('x', fontsize=12)
            ax.set_ylabel('y', fontsize=12)
            ax.set_zlabel('z', fontsize=12)
            ax.set_title(data.get('title', 'Surface 3D'), fontsize=16, fontweight='bold')
            
            return surf,
        
        anim = FuncAnimation(fig, animate, frames=frames, interval=1000/self.fps)
        
        writer = FFMpegWriter(fps=self.fps, bitrate=3000)
        anim.save(output_file, writer=writer, dpi=self.dpi)
        plt.close(fig)
        
        return output_file
    
    def render_3d_curve(self, data: Dict[str, Any]) -> str:
        """
        Rend une courbe 3D avec rotation
        
        Args:
            data: données de courbe 3D
            
        Returns:
            Chemin du fichier vidéo généré
        """
        output_file = self.generate_filename("math_curve_3d")
        
        fig = plt.figure(figsize=(12, 9))
        ax = fig.add_subplot(111, projection='3d')
        fig.patch.set_facecolor('white')
        
        x = np.array(data['x'])
        y = np.array(data['y'])
        z = np.array(data['z'])
        
        frames = self.fps * self.duration
        
        def animate(frame):
            ax.clear()
            angle = frame * 360 / frames
            ax.view_init(elev=20, azim=angle)
            
            line = ax.plot(x, y, z, 'b-', linewidth=2)
            
            ax.set_xlabel('x', fontsize=12)
            ax.set_ylabel('y', fontsize=12)
            ax.set_zlabel('z', fontsize=12)
            ax.set_title(data.get('title', 'Courbe 3D'), fontsize=16, fontweight='bold')
            
            return line
            
        anim = FuncAnimation(fig, animate, frames=frames, interval=1000/self.fps)
        
        writer = FFMpegWriter(fps=self.fps, bitrate=3000)
        anim.save(output_file, writer=writer, dpi=self.dpi)
        plt.close(fig)
        
        return output_file
    
    def render_molecule_3d(self, data: Dict[str, Any]) -> str:
        """
        Rend une molécule 3D avec rotation
        
        Args:
            data: données moléculaires (atomes et liaisons)
            
        Returns:
            Chemin du fichier vidéo généré
        """
        output_file = self.generate_filename("chemistry_molecule")
        
        fig = plt.figure(figsize=(12, 9))
        ax = fig.add_subplot(111, projection='3d')
        fig.patch.set_facecolor('white')
        
        atoms = data['atoms']
        bonds = data.get('bonds', [])
        
        frames = self.fps * self.duration
        
        # Couleurs atomiques CPK
        colors = {
            'H': '#FFFFFF', 'C': '#808080', 'N': '#0000FF',
            'O': '#FF0000', 'S': '#FFFF00', 'P': '#FFA500'
        }
        
        def animate(frame):
            ax.clear()
            angle = frame * 360 / frames
            ax.view_init(elev=20, azim=angle)
            
            artists = []
            # Dessiner les atomes
            for atom in atoms:
                pos = atom['position']
                element = atom['element']
                color = colors.get(element, '#888888')
                scatter = ax.scatter([pos[0]], [pos[1]], [pos[2]], 
                          c=color, s=500, alpha=0.9, edgecolors='black', linewidth=1)
                artists.append(scatter)
            
            # Dessiner les liaisons
            for bond in bonds:
                atom1 = atoms[bond[0]]['position']
                atom2 = atoms[bond[1]]['position']
                line = ax.plot([atom1[0], atom2[0]], 
                       [atom1[1], atom2[1]], 
                       [atom1[2], atom2[2]], 'k-', linewidth=3)
                artists.extend(line)
            
            ax.set_xlabel('x (Å)', fontsize=12)
            ax.set_ylabel('y (Å)', fontsize=12)
            ax.set_zlabel('z (Å)', fontsize=12)
            ax.set_title(data.get('title', 'Molécule 3D'), fontsize=16, fontweight='bold')
            
            return artists
            
        anim = FuncAnimation(fig, animate, frames=frames, interval=1000/self.fps)
        
        writer = FFMpegWriter(fps=self.fps, bitrate=3000)
        anim.save(output_file, writer=writer, dpi=self.dpi)
        plt.close(fig)
        
        return output_file
    
    def render_dna_helix(self, data: Dict[str, Any]) -> str:
        """
        Rend la double hélice d'ADN avec rotation
        
        Args:
            data: données de l'ADN
            
        Returns:
            Chemin du fichier vidéo généré
        """
        output_file = self.generate_filename("biology_dna")
        
        fig = plt.figure(figsize=(12, 9))
        ax = fig.add_subplot(111, projection='3d')
        fig.patch.set_facecolor('white')
        
        helix1 = data['helix1']
        helix2 = data['helix2']
        
        x1 = np.array(helix1['x'])
        y1 = np.array(helix1['y'])
        z1 = np.array(helix1['z'])
        
        x2 = np.array(helix2['x'])
        y2 = np.array(helix2['y'])
        z2 = np.array(helix2['z'])
        
        frames = self.fps * self.duration
        
        def animate(frame):
            ax.clear()
            angle = frame * 360 / frames
            ax.view_init(elev=15, azim=angle)
            
            artists = []
            # Brins d'ADN
            line1 = ax.plot(x1, y1, z1, 'b-', linewidth=3, label='Brin sens')
            line2 = ax.plot(x2, y2, z2, 'r-', linewidth=3, label='Brin antisens')
            artists.extend(line1 + line2)
            
            # Paires de bases
            for bp in data.get('base_pairs', [])[::2]:
                start = bp['start']
                end = bp['end']
                bp_line = ax.plot([start[0], end[0]], 
                       [start[1], end[1]], 
                       [start[2], end[2]], 'gray', linewidth=1.5, alpha=0.6)
                artists.extend(bp_line)
            
            ax.set_xlabel('x (nm)', fontsize=12)
            ax.set_ylabel('y (nm)', fontsize=12)
            ax.set_zlabel('z (nm)', fontsize=12)
            ax.set_title(data.get('title', 'ADN Double Hélice'), fontsize=16, fontweight='bold')
            ax.legend(fontsize=10)
            
            return artists
            
        anim = FuncAnimation(fig, animate, frames=frames, interval=1000/self.fps)
        
        writer = FFMpegWriter(fps=self.fps, bitrate=3000)
        anim.save(output_file, writer=writer, dpi=self.dpi)
        plt.close(fig)
        
        return output_file
