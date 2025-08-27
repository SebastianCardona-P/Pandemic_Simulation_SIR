import random
import math

class Individual:
    """Clase que representa un individuo en la simulación"""

    def __init__(self, x, y, age=None, state='S'):
        self.x = x
        self.y = y
        self.age = age
        self.state = state  # 'S': Susceptible, 'I': Infectado, 'R': Recuperado
        self.infection_time = 0
        self.vx = random.uniform(-5, 5)  # Velocidad en x
        self.vy = random.uniform(-5, 5)  # Velocidad en y
        self.confined = False
        self.vaccinated = False
        self.social_distance_factor = 1.0
        self.incubation_period = 0
        self.is_incubating = False

    def update_position(self, width, height, social_distancing=False):
        """Actualiza la posición del individuo"""
        if self.confined:
            return

        speed_factor = 0.7 if social_distancing else 1.0

        self.x += self.vx * speed_factor
        self.y += self.vy * speed_factor

        # Rebote en los bordes
        if self.x <= 0 or self.x >= width:
            self.vx *= -1
        if self.y <= 0 or self.y >= height:
            self.vy *= -1

        # Mantener dentro de los límites
        self.x = max(0, min(width, self.x))
        self.y = max(0, min(height, self.y))

    def distance_to(self, other):
        """Calcula la distancia a otro individuo"""
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

    def update_infection(self, recovery_rate, incubation_days):
        """Actualiza el estado de infección"""
        if self.state == 'I':
            self.infection_time += 1
            # Recuperación después del período de incubación + tiempo de infección
            if self.infection_time > incubation_days * 24:  # Asumiendo steps por día
                if random.random() < recovery_rate:
                    self.state = 'R'
                    self.infection_time = 0

        elif self.is_incubating:
            self.incubation_period += 1
            if self.incubation_period >= incubation_days * 24:
                self.state = 'I'
                self.is_incubating = False
                self.incubation_period = 0

    def get_color(self):
        """Retorna el color según el estado"""
        if self.state == 'S' and self.is_incubating != True:
            return (0, 255, 0) if not self.vaccinated else (0, 200, 255)  # Verde o azul claro
        elif self.state == 'I':
            return (255, 0, 0)  # Rojo
        elif self.state == 'R':
            return (128, 128, 128)  # Gris
        elif self.is_incubating:
            return (255, 165, 0)  # Naranja
        return (255, 255, 255)  # Blanco por defecto
