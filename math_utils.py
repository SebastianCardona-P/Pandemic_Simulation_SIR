"""
Utilidades matemáticas para el modelo SIR
Implementación de las ecuaciones diferenciales y análisis matemático
"""

import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

class SIRMathModel:
    """Modelo matemático puro del SIR usando ecuaciones diferenciales"""

    def __init__(self, transmission_rate, recovery_rate, population_size):
        self.beta = transmission_rate  # Tasa de transmisión (a)
        self.gamma = recovery_rate     # Tasa de recuperación (b)
        self.N = population_size       # Población total

    def sir_model(self, y, t):
        """
        Sistema de ecuaciones diferenciales del modelo SIR
        dS/dt = -β*S*I/N
        dI/dt = β*S*I/N - γ*I
        dR/dt = γ*I
        """
        S, I, R = y

        dS_dt = -self.beta * S * I / self.N
        dI_dt = self.beta * S * I / self.N - self.gamma * I
        dR_dt = self.gamma * I

        return [dS_dt, dI_dt, dR_dt]

    def get_r0(self):
        """Calcula el número básico de reproducción R0 = β/γ"""
        return self.beta / self.gamma

    def solve_sir(self, initial_conditions, time_points):
        """
        Resuelve el sistema de ecuaciones diferenciales

        Args:
            initial_conditions: [S0, I0, R0] condiciones iniciales
            time_points: array de puntos de tiempo

        Returns:
            Solución del sistema: [S(t), I(t), R(t)]
        """
        solution = odeint(self.sir_model, initial_conditions, time_points)
        return solution.T

    def find_peak_infection(self, initial_conditions, max_time=365):
        """Encuentra el pico de infección y el tiempo en que ocurre"""
        t = np.linspace(0, max_time, max_time * 10)
        S, I, R = self.solve_sir(initial_conditions, t)

        peak_idx = np.argmax(I)
        peak_time = t[peak_idx]
        peak_infections = I[peak_idx]

        return peak_time, peak_infections

    def calculate_final_size(self, initial_conditions):
        """
        Calcula el tamaño final de la epidemia (total de recuperados)
        usando la relación: R∞ = N - S∞
        donde S∞ satisface: S∞ = S0 * exp(-R0 * (R∞/N))
        """
        S0, I0, R0_initial = initial_conditions
        R0 = self.get_r0()

        # Resolver numéricamente para S_infinity
        from scipy.optimize import fsolve

        def equation(S_inf):
            return S_inf - S0 * np.exp(-R0 * (self.N - S_inf) / self.N)

        S_infinity = fsolve(equation, S0/2)[0]
        R_infinity = self.N - S_infinity

        return R_infinity, S_infinity

    def get_epidemic_threshold(self):
        """
        Retorna el umbral epidémico
        Si R0 > 1, habrá epidemia
        Si R0 <= 1, la enfermedad se extinguirá
        """
        R0 = self.get_r0()
        return R0, R0 > 1

    def calculate_herd_immunity_threshold(self):
        """
        Calcula el umbral de inmunidad de rebaño
        Hc = 1 - 1/R0
        """
        R0 = self.get_r0()
        if R0 <= 1:
            return 0  # No se necesita inmunidad de rebaño
        return 1 - 1/R0

class EpidemicAnalyzer:
    """Analizador de epidemias con métricas adicionales"""

    @staticmethod
    def calculate_attack_rate(initial_susceptible, final_recovered):
        """Calcula la tasa de ataque (porcentaje de población infectada)"""
        return (final_recovered / initial_susceptible) * 100

    @staticmethod
    def calculate_case_fatality_rate(total_cases, deaths):
        """Calcula la tasa de letalidad (solo si se implementa mortalidad)"""
        if total_cases == 0:
            return 0
        return (deaths / total_cases) * 100

    @staticmethod
    def calculate_doubling_time(infected_history, time_history):
        """Calcula el tiempo de duplicación durante la fase exponencial"""
        if len(infected_history) < 10:
            return None

        # Encontrar la fase exponencial (primeros datos donde I está creciendo)
        growth_phase = []
        for i in range(1, min(len(infected_history), 20)):
            if infected_history[i] > infected_history[i-1]:
                growth_phase.append((time_history[i], np.log(infected_history[i])))

        if len(growth_phase) < 5:
            return None

        # Regresión lineal en escala logarítmica
        times = np.array([x[0] for x in growth_phase])
        log_cases = np.array([x[1] for x in growth_phase])

        growth_rate = np.polyfit(times, log_cases, 1)[0]

        if growth_rate <= 0:
            return None

        doubling_time = np.log(2) / growth_rate
        return doubling_time

    @staticmethod
    def calculate_effective_reproduction_number(S_t, N, R0):
        """
        Calcula el número efectivo de reproducción Rt = R0 * (S(t)/N)
        """
        return R0 * (S_t / N)

def create_comparative_analysis(scenarios, time_points):
    """
    Crea un análisis comparativo de diferentes escenarios

    Args:
        scenarios: Lista de diccionarios con parámetros para cada escenario
        time_points: Puntos de tiempo para la simulación
    """
    plt.figure(figsize=(15, 10))

    colors = ['blue', 'red', 'green', 'orange', 'purple']

    for i, scenario in enumerate(scenarios):
        model = SIRMathModel(
            scenario['transmission_rate'],
            scenario['recovery_rate'],
            scenario['population']
        )

        initial_conditions = [
            scenario['population'] - scenario['initial_infected'],
            scenario['initial_infected'],
            0
        ]

        S, I, R = model.solve_sir(initial_conditions, time_points)

        color = colors[i % len(colors)]
        label = scenario.get('name', f'Escenario {i+1}')

        plt.subplot(2, 2, 1)
        plt.plot(time_points, S, color=color, linestyle='-', alpha=0.7, label=f'{label} - S')
        plt.plot(time_points, I, color=color, linestyle='--', alpha=0.7, label=f'{label} - I')
        plt.plot(time_points, R, color=color, linestyle=':', alpha=0.7, label=f'{label} - R')

        plt.subplot(2, 2, 2)
        plt.plot(time_points, I, color=color, label=f'{label} (R0={model.get_r0():.2f})')

        plt.subplot(2, 2, 3)
        # Gráfico de fase S vs I
        plt.plot(S, I, color=color, label=label)

        plt.subplot(2, 2, 4)
        # Número efectivo de reproducción
        Rt = [EpidemicAnalyzer.calculate_effective_reproduction_number(s, scenario['population'], model.get_r0()) for s in S]
        plt.plot(time_points, Rt, color=color, label=label)

    plt.subplot(2, 2, 1)
    plt.xlabel('Tiempo (días)')
    plt.ylabel('Número de personas')
    plt.title('Evolución temporal SIR')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.subplot(2, 2, 2)
    plt.xlabel('Tiempo (días)')
    plt.ylabel('Infectados')
    plt.title('Curva de infectados')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.subplot(2, 2, 3)
    plt.xlabel('Susceptibles')
    plt.ylabel('Infectados')
    plt.title('Diagrama de fase S-I')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.subplot(2, 2, 4)
    plt.xlabel('Tiempo (días)')
    plt.ylabel('Rt')
    plt.title('Número efectivo de reproducción')
    plt.axhline(y=1, color='black', linestyle='--', alpha=0.5, label='Rt = 1')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    return plt
