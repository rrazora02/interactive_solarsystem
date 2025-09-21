import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Circle
from matplotlib.widgets import Button, Slider
import random

plt.style.use('dark_background')

class SolarSystemSimulation:
    def __init__(self):
        self.planets = {
            "Mercury": {"dist": 2.5, "radius": 0.15, "color": "#8C7853", "speed": 0.04, "trail": [], "visible": True},
            "Venus": {"dist": 4.0, "radius": 0.25, "color": "#FFC649", "speed": 0.015, "trail": [], "visible": True},
            "Earth": {"dist": 6.0, "radius": 0.28, "color": "#6B93D6", "speed": 0.01, "trail": [], "visible": True},
            "Mars": {"dist": 8.5, "radius": 0.20, "color": "#CD5C5C", "speed": 0.008, "trail": [], "visible": True},
            "Jupiter": {"dist": 12.0, "radius": 0.60, "color": "#D8CA9D", "speed": 0.002, "trail": [], "visible": True},
            "Saturn": {"dist": 16.0, "radius": 0.50, "color": "#FAD5A5", "speed": 0.0016, "trail": [], "visible": True},
            "Uranus": {"dist": 20.0, "radius": 0.35, "color": "#4FD0E7", "speed": 0.001, "trail": [], "visible": True},
            "Neptune": {"dist": 24.0, "radius": 0.35, "color": "#4B70DD", "speed": 0.0008, "trail": [], "visible": True},
        }
        
        self.speed_multiplier = 1.0
        self.show_trails = True
        self.show_orbits = True
        self.paused = False
        
        self.setup_figure()
        self.create_controls()
        
    def setup_figure(self):
        self.fig = plt.figure(figsize=(14, 10))
        self.fig.patch.set_facecolor('black')
        
        # Main plot
        self.ax = plt.subplot2grid((4, 4), (0, 0), colspan=3, rowspan=4)
        self.ax.set_facecolor('black')
        self.ax.set_xlim(-30, 30)
        self.ax.set_ylim(-30, 30)
        self.ax.set_aspect('equal')
        self.ax.axis('off')
        
        # Add stars
        stars_x = [random.uniform(-30, 30) for _ in range(300)]
        stars_y = [random.uniform(-30, 30) for _ in range(300)]
        self.ax.scatter(stars_x, stars_y, s=np.random.uniform(0.5, 2, 300), 
                       c='white', alpha=np.random.uniform(0.3, 0.8, 300))
        
        # Sun with enhanced glow
        sun_glow = Circle((0, 0), 1.5, color='yellow', alpha=0.2)
        self.ax.add_patch(sun_glow)
        sun_glow2 = Circle((0, 0), 1.0, color='orange', alpha=0.4)
        self.ax.add_patch(sun_glow2)
        self.sun = Circle((0, 0), 0.7, color='#FFD700', ec='orange', linewidth=2)
        self.ax.add_patch(self.sun)
        
        # Initialize planet elements
        self.planet_patches = {}
        self.orbit_patches = {}
        self.trail_lines = {}
        self.planet_labels = {}
        
        for name, data in self.planets.items():
            # Planet
            planet = Circle((data["dist"], 0), data["radius"], color=data["color"], 
                        ec='white', linewidth=1, alpha=0.9)
            self.ax.add_patch(planet)
            self.planet_patches[name] = planet
            
            # Orbit
            orbit = Circle((0, 0), data["dist"], color='gray', fill=False, 
                        linestyle=':', linewidth=1, alpha=0.3)
            self.ax.add_patch(orbit)
            self.orbit_patches[name] = orbit
            
            # Trail
            trail_line, = self.ax.plot([], [], color=data["color"], alpha=0.4, linewidth=1.5)
            self.trail_lines[name] = trail_line
            
            # Label
            label = self.ax.text(data["dist"] + 1, 0, name, color='white', fontsize=9, 
                            ha='left', va='center', alpha=0.9, weight='bold')
            self.planet_labels[name] = label
        
        self.fig.suptitle('Interactive Solar System Simulation', fontsize=16, color='white')
        
    def create_controls(self):
        control_ax = plt.subplot2grid((4, 4), (0, 3), rowspan=4)
        control_ax.set_facecolor('black')
        control_ax.axis('off')

        speed_ax = plt.axes([0.78, 0.8, 0.15, 0.03])
        self.speed_slider = Slider(speed_ax, 'Speed', 0.1, 5.0, valinit=1.0, 
                                facecolor='lightblue', edgecolor='white')
        self.speed_slider.on_changed(self.update_speed)
        
        # Pause/Play button
        pause_ax = plt.axes([0.78, 0.7, 0.08, 0.05])
        self.pause_button = Button(pause_ax, 'Pause', color='lightcoral', hovercolor='red')
        self.pause_button.on_clicked(self.toggle_pause)
        
        trail_ax = plt.axes([0.87, 0.7, 0.06, 0.05])
        self.trail_button = Button(trail_ax, 'Trails', color='lightgreen', hovercolor='green')
        self.trail_button.on_clicked(self.toggle_trails)
        
        orbit_ax = plt.axes([0.78, 0.6, 0.08, 0.05])
        self.orbit_button = Button(orbit_ax, 'Orbits', color='lightblue', hovercolor='blue')
        self.orbit_button.on_clicked(self.toggle_orbits)

        reset_ax = plt.axes([0.87, 0.6, 0.06, 0.05])
        self.reset_button = Button(reset_ax, 'Reset', color='yellow', hovercolor='orange')
        self.reset_button.on_clicked(self.reset_simulation)
        
    def update_speed(self, val):
        self.speed_multiplier = self.speed_slider.val
        
    def toggle_pause(self, event):
        self.paused = not self.paused
        self.pause_button.label.set_text('Play' if self.paused else 'Pause')
        
    def toggle_trails(self, event):
        self.show_trails = not self.show_trails
        if not self.show_trails:
            for trail in self.trail_lines.values():
                trail.set_data([], [])
                
    def toggle_orbits(self, event):
        self.show_orbits = not self.show_orbits
        for orbit in self.orbit_patches.values():
            orbit.set_visible(self.show_orbits)
            
    def reset_simulation(self, event):
        for data in self.planets.values():
            data["trail"] = []
        for trail in self.trail_lines.values():
            trail.set_data([], [])
            
    def animate(self, frame):
        if self.paused:
            return []
            
        for name, data in self.planets.items():
            if not data["visible"]:
                continue
                
            angle = frame * data["speed"] * self.speed_multiplier
            x = data["dist"] * np.cos(angle)
            y = data["dist"] * np.sin(angle)
            
            self.planet_patches[name].center = (x, y)
    
            label_x = x + data["radius"] + 0.8
            label_y = y + 0.3
            self.planet_labels[name].set_position((label_x, label_y))
            
            if self.show_trails:
                data["trail"].append((x, y))
                if len(data["trail"]) > 150:
                    data["trail"].pop(0)
                
                if len(data["trail"]) > 1:
                    trail_x, trail_y = zip(*data["trail"])
                    self.trail_lines[name].set_data(trail_x, trail_y)
        
        return (list(self.planet_patches.values()) + 
                list(self.planet_labels.values()) + 
                list(self.trail_lines.values()))
    
    def run(self):
        self.ani = animation.FuncAnimation(self.fig, self.animate, frames=3000, 
                                        interval=30, blit=True, repeat=True)
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    sim = SolarSystemSimulation()
    sim.run()
