import pygame
import pygame_gui
import sys
from sir_simulation import SIRSimulation
from visualizer import GraphVisualizer

class PandemicSimulationGUI:
    """Interfaz gráfica principal para la simulación de pandemia"""

    def __init__(self):
        pygame.init()

        # Configuración de la ventana
        self.width = 1400
        self.height = 800
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Simulación de Pandemia - Modelo SIR")

        # Colores
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.GRAY = (128, 128, 128)
        self.LIGHT_GRAY = (200, 200, 200)

        # Área de simulación
        self.sim_width = 700
        self.sim_height = 500
        self.sim_x = 20
        self.sim_y = 50

        # Manager para la interfaz
        self.ui_manager = pygame_gui.UIManager((self.width, self.height))

        # Simulación
        self.simulation = SIRSimulation(self.sim_width, self.sim_height)
        self.visualizer = GraphVisualizer()

        # Estados
        self.running = True
        self.simulation_running = False
        self.clock = pygame.time.Clock()
        
        # Optimización para gráficos
        self.graph_update_counter = 0
        self.graph_update_frequency = 5  # Actualizar gráfico cada 5 frames
        self.cached_graph_surface = None
        
        # Optimización para parámetros
        self.last_parameter_update = 0
        self.parameter_update_frequency = 10  # Actualizar parámetros cada 10 frames

        self.create_ui_elements()

    def create_ui_elements(self):
        """Crea los elementos de la interfaz de usuario"""
        # Panel de controles
        panel_x = self.sim_width + 40

        # Parámetros de población
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x, 20, 200, 30),
            text='PARÁMETROS DE POBLACIÓN',
            manager=self.ui_manager
        )

        self.population_slider = pygame_gui.elements.UIHorizontalSlider(
            relative_rect=pygame.Rect(panel_x, 50, 200, 20),
            start_value=1000,
            value_range=(100, 3000),
            manager=self.ui_manager
        )

        self.population_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x + 210, 50, 100, 20),
            text='1000',
            manager=self.ui_manager
        )

        # Parámetros del modelo SIR
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x, 90, 200, 30),
                text='PARÁMETROS DEL MODELO',
            manager=self.ui_manager
        )

        # Tasa de transmisión
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x, 120, 150, 20),
            text='Tasa Transmisión:',
            manager=self.ui_manager
        )

        self.transmission_slider = pygame_gui.elements.UIHorizontalSlider(
            relative_rect=pygame.Rect(panel_x, 140, 200, 20),
            start_value=0.3,
            value_range=(0.01, 1.0),
            manager=self.ui_manager
        )

        self.transmission_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x + 210, 140, 100, 20),
            text='0.30',
            manager=self.ui_manager
        )

        # Tasa de recuperación
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x, 170, 150, 20),
            text='Tasa Recuperación:',
            manager=self.ui_manager
        )

        self.recovery_slider = pygame_gui.elements.UIHorizontalSlider(
            relative_rect=pygame.Rect(panel_x, 190, 200, 20),
            start_value=0.1,
            value_range=(0.01, 0.5),
            manager=self.ui_manager
        )

        self.recovery_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x + 210, 190, 100, 20),
            text='0.10',
            manager=self.ui_manager
        )

        # Período de incubación
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x, 220, 150, 20),
            text='Incubación (días):',
            manager=self.ui_manager
        )

        self.incubation_slider = pygame_gui.elements.UIHorizontalSlider(
            relative_rect=pygame.Rect(panel_x, 240, 200, 20),
            start_value=5,
            value_range=(0, 21),
            manager=self.ui_manager
        )

        self.incubation_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x + 210, 240, 100, 20),
            text='5',
            manager=self.ui_manager
        )

        # Medidas de control
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x, 280, 200, 30),
            text='MEDIDAS DE CONTROL',
            manager=self.ui_manager
        )

        self.social_distance_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(panel_x, 310, 150, 30),
            text='Distanciamiento Social',
            manager=self.ui_manager
        )

        self.confinement_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(panel_x, 350, 150, 30),
            text='Confinamiento',
            manager=self.ui_manager
        )

        self.vaccination_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(panel_x, 390, 150, 30),
            text='Iniciar Vacunación',
            manager=self.ui_manager
        )

        # Tasa de vacunación
        self.vaccination_slider = pygame_gui.elements.UIHorizontalSlider(
            relative_rect=pygame.Rect(panel_x, 430, 200, 20),
            start_value=0.01,
            value_range=(0.001, 0.1),
            manager=self.ui_manager
        )

        self.vaccination_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x + 210, 430, 100, 20),
            text='1.0%',
            manager=self.ui_manager
        )

        # Controles de simulación
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(panel_x, 470, 200, 30),
            text='CONTROLES',
            manager=self.ui_manager
        )

        self.start_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(panel_x, 500, 100, 40),
            text='Iniciar',
            manager=self.ui_manager
        )

        self.pause_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(panel_x + 110, 500, 100, 40),
            text='Pausar',
            manager=self.ui_manager
        )

        self.reset_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(panel_x, 550, 100, 40),
            text='Reiniciar',
            manager=self.ui_manager
        )

        # Área de estadísticas
        self.stats_rect = pygame.Rect(panel_x, 600, 300, 150)

    def handle_events(self):
        """Maneja los eventos de Pygame"""
        time_delta = self.clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Corregir la detección de eventos de pygame_gui
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == self.start_button:
                    if not self.simulation_running:
                        self.start_simulation()

                elif event.ui_element == self.pause_button:
                    self.simulation_running = not self.simulation_running
                    self.pause_button.set_text('Reanudar' if not self.simulation_running else 'Pausar')

                elif event.ui_element == self.reset_button:
                    self.reset_simulation()

                elif event.ui_element == self.social_distance_button:
                    self.simulation.social_distancing = not self.simulation.social_distancing
                    text = 'Desactivar Dist. Social' if self.simulation.social_distancing else 'Distanciamiento Social'
                    self.social_distance_button.set_text(text)

                elif event.ui_element == self.confinement_button:
                    self.simulation.confinement = not self.simulation.confinement
                    text = 'Desactivar Confinamiento' if self.simulation.confinement else 'Confinamiento'
                    self.confinement_button.set_text(text)

                elif event.ui_element == self.vaccination_button:
                    self.simulation.vaccination_active = not self.simulation.vaccination_active
                    text = 'Detener Vacunación' if self.simulation.vaccination_active else 'Iniciar Vacunación'
                    self.vaccination_button.set_text(text)

            elif event.type == pygame_gui.UI_HORIZONTAL_SLIDER_MOVED:
                # Actualizar parámetros inmediatamente cuando cambian los sliders
                self.update_parameters()

            self.ui_manager.process_events(event)

        self.ui_manager.update(time_delta)

    def update_parameters(self):
        """Actualiza los parámetros de la simulación"""
        # Actualizar labels
        self.population_label.set_text(str(int(self.population_slider.get_current_value())))
        self.transmission_label.set_text(f'{self.transmission_slider.get_current_value():.2f}')
        self.recovery_label.set_text(f'{self.recovery_slider.get_current_value():.2f}')
        self.incubation_label.set_text(str(int(self.incubation_slider.get_current_value())))
        self.vaccination_label.set_text(f'{self.vaccination_slider.get_current_value()*100:.1f}%')

        # Actualizar parámetros de simulación
        self.simulation.transmission_rate = self.transmission_slider.get_current_value()
        self.simulation.recovery_rate = self.recovery_slider.get_current_value()
        self.simulation.incubation_days = int(self.incubation_slider.get_current_value())
        self.simulation.vaccination_rate = self.vaccination_slider.get_current_value()

    def start_simulation(self):
        """Inicia la simulación"""
        population_size = int(self.population_slider.get_current_value())
        self.simulation.initialize_population(population_size)
        self.simulation_running = True
        self.start_button.set_text('Ejecutando...')

    def reset_simulation(self):
        """Reinicia la simulación"""
        self.simulation.reset_simulation()
        self.simulation_running = False
        self.start_button.set_text('Iniciar')
        self.pause_button.set_text('Pausar')

    def draw_simulation_area(self):
        """Dibuja el área de simulación"""
        # Fondo del área de simulación
        sim_rect = pygame.Rect(self.sim_x, self.sim_y, self.sim_width, self.sim_height)
        pygame.draw.rect(self.screen, self.WHITE, sim_rect)
        pygame.draw.rect(self.screen, self.BLACK, sim_rect, 2)

        # Área de confinamiento
        if self.simulation.confinement:
            conf_rect = pygame.Rect(self.sim_x + self.sim_width - 100, self.sim_y, 100, self.sim_height)
            pygame.draw.rect(self.screen, self.LIGHT_GRAY, conf_rect)
            pygame.draw.rect(self.screen, self.BLACK, conf_rect, 1)

        # Dibujar individuos
        for individual in self.simulation.population:
            color = individual.get_color()
            x = int(self.sim_x + individual.x)
            y = int(self.sim_y + individual.y)
            pygame.draw.circle(self.screen, color, (x, y), 3)

    def draw_statistics(self):
        """Dibuja las estadísticas actuales"""
        stats = self.simulation.get_current_statistics()

        pygame.draw.rect(self.screen, self.WHITE, self.stats_rect)
        pygame.draw.rect(self.screen, self.BLACK, self.stats_rect, 2)

        font = pygame.font.Font(None, 24)
        y_offset = self.stats_rect.y + 10

        texts = [
            f"Día: {stats['day']}",
            f"Susceptibles: {stats['susceptible']}",
            f"Infectados: {stats['infected']}",
            f"Recuperados: {stats['recovered']}",
            f"Vacunados: {stats['vaccinated']}",
            f"R0: {stats['R0']:.2f}"
        ]

        for i, text in enumerate(texts):
            color = self.BLACK
            if 'Susceptibles' in text:
                color = (0, 255, 0)
            elif 'Infectados' in text:
                color = (255, 0, 0)
            elif 'Recuperados' in text:
                color = (128, 128, 128)
            elif 'Vacunados' in text:
                color = (0, 200, 255)

            surface = font.render(text, True, color)
            self.screen.blit(surface, (self.stats_rect.x + 10, y_offset + i * 25))

    def run(self):
        """Bucle principal de la aplicación"""
        while self.running:
            self.handle_events()

            if self.simulation_running and not self.simulation.is_simulation_ended():
                self.simulation.update_simulation()
                
                # Actualizar parámetros con menor frecuencia para mejor rendimiento
                self.last_parameter_update += 1
                if self.last_parameter_update >= self.parameter_update_frequency:
                    self.update_parameters()
                    self.last_parameter_update = 0
                    
            elif self.simulation.is_simulation_ended() and self.simulation_running:
                self.simulation_running = False
                self.start_button.set_text('Simulación Terminada')

            # Dibujar
            self.screen.fill(self.GRAY)
            self.draw_simulation_area()
            self.draw_statistics()

            # Dibujar gráfico con optimización
            if len(self.simulation.time_history) > 1:
                self.graph_update_counter += 1
                
                # Solo actualizar el gráfico cada ciertos frames
                if self.graph_update_counter >= self.graph_update_frequency or self.cached_graph_surface is None:
                    self.cached_graph_surface = self.visualizer.create_graph(
                        self.simulation.time_history,
                        self.simulation.susceptible_history,
                        self.simulation.infected_history,
                        self.simulation.recovered_history
                    )
                    self.graph_update_counter = 0
                
                # Usar el gráfico cacheado
                if self.cached_graph_surface:
                    self.screen.blit(self.cached_graph_surface, (50, 570))

            self.ui_manager.draw_ui(self.screen)
            pygame.display.flip()
            
            # Mantener 60 FPS constantes
            self.clock.tick(60)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    app = PandemicSimulationGUI()
    app.run()
