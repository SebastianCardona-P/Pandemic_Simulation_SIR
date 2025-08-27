import random
from individual import Individual

class SIRSimulation:
    """Clase principal para la simulación del modelo SIR"""

    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.population = []
        self.time = 0
        self.max_days = 365
        self.steps_per_day = 24

        # Parámetros del modelo SIR
        self.transmission_rate = 0.3  # Tasa de transmisión (a)
        self.recovery_rate = 0.1      # Tasa de recuperación (b)
        self.incubation_days = 5      # Período de incubación
        self.infection_radius = 20    # Radio de infección

        # Medidas de control
        self.social_distancing = False
        self.confinement = False
        self.vaccination_rate = 0.0
        self.vaccination_active = False

        # Datos para gráficos
        self.susceptible_history = []
        self.infected_history = []
        self.recovered_history = []
        self.time_history = []

    def initialize_population(self, total_population, initial_infected=None):
        """Inicializa la población con individuos"""
        self.population = []

        if initial_infected is None:
            initial_infected = max(2, total_population // 100) # 1% infectados iniciales

        for _ in range(total_population): # Crear individuos
            x = random.uniform(0, self.width)
            y = random.uniform(0, self.height)
            age = random.randint(1, 90)

            individual = Individual(x, y, age)
            self.population.append(individual)

        # Infectar individuos iniciales aleatoriamente
        infected_indices = random.sample(range(total_population), initial_infected)
        for idx in infected_indices:
            self.population[idx].state = 'I'

    def get_r0(self):
        """Calcula el número básico de reproducción R0"""
        return self.transmission_rate / self.recovery_rate

    def update_infections(self):
        """Actualiza las infecciones usando el modelo SIR"""
        susceptible = [ind for ind in self.population if ind.state == 'S' and not ind.vaccinated and not ind.is_incubating]
        infected = [ind for ind in self.population if ind.state == 'I']

        if not infected or not susceptible:
            return

        new_infections = []

        # Optimización: usar un radio más pequeño para reducir cálculos
        infection_radius_sq = self.infection_radius ** 2  # Evitar sqrt en comparaciones

        for susceptible_ind in susceptible:
            infection_probability = 0
            close_infected = 0  # Contar infectados cercanos

            for infected_ind in infected:
                # Optimización: usar distancia al cuadrado para evitar sqrt
                distance_sq = ((susceptible_ind.x - infected_ind.x) ** 2 + 
                              (susceptible_ind.y - infected_ind.y) ** 2)

                if distance_sq < infection_radius_sq:
                    close_infected += 1
                    # Probabilidad basada en la distancia y parámetros del modelo
                    distance = distance_sq ** 0.5  # Solo calcular sqrt cuando es necesario
                    contact_probability = max(0, 1 - distance / self.infection_radius)

                    # Ajuste por distanciamiento social, si está activo, entonces reduce la probabilidad
                    if self.social_distancing:
                        contact_probability *= 0.3

                    # Ecuación SIR: dS/dt = -a*S*I/N
                    infection_prob = (self.transmission_rate * contact_probability *
                                    len(infected) / len(self.population))

                    infection_probability += infection_prob

            # Limitar probabilidad máxima y aplicar factores de edad
            if close_infected > 0:  # Solo calcular si hay infectados cerca
                # Si tiene más de 60 años, aumentar probabilidad de infección un 20%
                if susceptible_ind.age > 70:
                    infection_probability *= 1.2
                elif susceptible_ind.age > 50:
                    infection_probability *= 1.1

                if random.random() < infection_probability:
                    new_infections.append(susceptible_ind)

        # Aplicar nuevas infecciones (período de incubación)
        for individual in new_infections:
            individual.is_incubating = True
            individual.incubation_period = 0

    def update_recoveries(self):
        """Actualiza las recuperaciones usando el modelo SIR"""
        for individual in self.population:
            individual.update_infection(self.recovery_rate, self.incubation_days)

    def apply_vaccination(self):
        """Aplica vacunación a la población susceptible"""
        if not self.vaccination_active:
            return

        susceptible = [ind for ind in self.population if ind.state == 'S' and not ind.vaccinated]

        num_to_vaccinate = int(len(susceptible) * self.vaccination_rate)
        if num_to_vaccinate > 0:
            to_vaccinate = random.sample(susceptible, min(num_to_vaccinate, len(susceptible)))
            for individual in to_vaccinate:
                individual.vaccinated = True

    def apply_confinement(self):
        """Aplica confinamiento a individuos infectados"""
        if self.confinement:
            for individual in self.population:
                if individual.state == 'I':
                    individual.confined = True
                    # Mover a área de confinamiento
                    individual.x = self.width - 100 + random.uniform(0, 80)
                    individual.y = random.uniform(0, self.height)
                elif individual.state == 'R':
                    individual.confined = False

    def update_simulation(self):
        """Actualiza un paso de la simulación"""
        # Actualizar posiciones
        for individual in self.population:
            individual.update_position(self.width, self.height, self.social_distancing)

        # Aplicar medidas de control
        self.apply_vaccination()
        self.apply_confinement()

        # Actualizar infecciones y recuperaciones
        self.update_infections()
        self.update_recoveries()

        # Actualizar tiempo
        self.time += 1

        # Guardar datos para gráficos cada día (cada steps_per_day pasos)
        # Optimización: reducir frecuencia de guardado de estadísticas
        if self.time % (self.steps_per_day // 2) == 0:  # Guardar cada medio día
            self.record_statistics()

    def record_statistics(self):
        """Registra estadísticas para los gráficos"""
        susceptible = len([ind for ind in self.population if ind.state == 'S'])
        infected = len([ind for ind in self.population if ind.state == 'I' or ind.is_incubating])
        recovered = len([ind for ind in self.population if ind.state == 'R'])

        self.susceptible_history.append(susceptible)
        self.infected_history.append(infected)
        self.recovered_history.append(recovered)
        self.time_history.append(self.time // self.steps_per_day)

    def get_current_statistics(self):
        """Retorna estadísticas actuales"""
        susceptible = len([ind for ind in self.population if ind.state == 'S'])
        infected = len([ind for ind in self.population if ind.state == 'I' or ind.is_incubating])
        recovered = len([ind for ind in self.population if ind.state == 'R'])
        vaccinated = len([ind for ind in self.population if ind.vaccinated])

        return {
            'susceptible': susceptible,
            'infected': infected,
            'recovered': recovered,
            'vaccinated': vaccinated,
            'total': len(self.population),
            'day': self.time // self.steps_per_day,
            'R0': self.get_r0()
        }

    def is_simulation_ended(self):
        """Verifica si la simulación ha terminado"""
        infected = len([ind for ind in self.population if ind.state == 'I' or ind.is_incubating])
        day = self.time // self.steps_per_day

        return infected == 0 or day >= self.max_days

    def reset_simulation(self):
        """Reinicia la simulación"""
        self.time = 0
        self.susceptible_history = []
        self.infected_history = []
        self.recovered_history = []
        self.time_history = []

        for individual in self.population:
            individual.state = 'S'
            individual.infection_time = 0
            individual.confined = False
            individual.vaccinated = False
            individual.is_incubating = False
            individual.incubation_period = 0
