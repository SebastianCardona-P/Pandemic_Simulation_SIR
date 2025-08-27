import matplotlib.pyplot as plt
import matplotlib.backends.backend_agg as agg
import pygame

class GraphVisualizer:
    """Clase para visualizar los gráficos de la simulación SIR"""

    def __init__(self, width=500, height=200):
        self.width = width
        self.height = height
        self.fig = plt.figure(figsize=(self.width/100, self.height/100), dpi=100)
        self.ax = self.fig.add_subplot(111)
        
        # Optimización: reutilizar el canvas
        self.canvas = agg.FigureCanvasAgg(self.fig)

    def create_graph(self, time_data, susceptible_data, infected_data, recovered_data):
        """Crea el gráfico de la simulación SIR"""
        self.ax.clear()

        # Configurar el gráfico
        self.ax.plot(time_data, susceptible_data, 'g-', label='Susceptibles', linewidth=2)
        self.ax.plot(time_data, infected_data, 'r-', label='Infectados', linewidth=2)
        self.ax.plot(time_data, recovered_data, 'gray', label='Recuperados', linewidth=2)

        self.ax.set_xlabel('Días')
        self.ax.set_ylabel('Número de Personas')
        self.ax.set_title('Evolución del Modelo SIR')
        self.ax.legend()
        self.ax.grid(True, alpha=0.3)

        # Ajustar diseño
        self.fig.tight_layout()

        # Convertir a superficie de Pygame optimizado
        self.canvas.draw()
        renderer = self.canvas.get_renderer()

        # Usar buffer_rgba() en lugar de tostring_rgb() para versiones más recientes
        try:
            raw_data = renderer.buffer_rgba()
            size = self.canvas.get_width_height()
            surf = pygame.image.frombuffer(raw_data, size, 'RGBA')
        except AttributeError:
            # Fallback para versiones más antiguas
            try:
                raw_data = renderer.tostring_argb()
                size = self.canvas.get_width_height()
                surf = pygame.image.fromstring(raw_data, size, 'ARGB')
            except AttributeError:
                # Último fallback
                raw_data = renderer.tobytes()
                size = self.canvas.get_width_height()
                surf = pygame.image.frombuffer(raw_data, size, 'RGBA')

        return surf

    def create_phase_plot(self, susceptible_data, infected_data):
        """Crea un gráfico de fase S vs I"""
        self.ax.clear()

        self.ax.plot(susceptible_data, infected_data, 'b-', linewidth=2)
        self.ax.set_xlabel('Susceptibles')
        self.ax.set_ylabel('Infectados')
        self.ax.set_title('Diagrama de Fase S-I')
        self.ax.grid(True, alpha=0.3)

        self.fig.tight_layout()

        canvas = agg.FigureCanvasAgg(self.fig)
        canvas.draw()
        renderer = canvas.get_renderer()
        raw_data = renderer.tostring_rgb()
        size = canvas.get_width_height()

        surf = pygame.image.fromstring(raw_data, size, 'RGB')
        return surf

    def save_final_graph(self, time_data, susceptible_data, infected_data, recovered_data, filename):
        """Guarda el gráfico final de la simulación"""
        plt.figure(figsize=(12, 8))

        plt.plot(time_data, susceptible_data, 'g-', label='Susceptibles', linewidth=3)
        plt.plot(time_data, infected_data, 'r-', label='Infectados', linewidth=3)
        plt.plot(time_data, recovered_data, 'gray', label='Recuperados', linewidth=3)

        plt.xlabel('Días', fontsize=14)
        plt.ylabel('Número de Personas', fontsize=14)
        plt.title('Simulación de Pandemia - Modelo SIR', fontsize=16)
        plt.legend(fontsize=12)
        plt.grid(True, alpha=0.3)

        # Estadísticas finales
        total_population = susceptible_data[0] + infected_data[0] + recovered_data[0]
        final_recovered = recovered_data[-1]
        attack_rate = (final_recovered / total_population) * 100

        plt.text(0.02, 0.98, f'Población Total: {total_population}',
                transform=plt.gca().transAxes, fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        plt.text(0.02, 0.90, f'Tasa de Ataque: {attack_rate:.1f}%',
                transform=plt.gca().transAxes, fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.close()
