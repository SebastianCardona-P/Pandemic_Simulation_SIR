# Simulación de Pandemia - Modelo SIR

## Descripción

Este proyecto implementa una simulación interactiva del modelo epidemiológico SIR (Susceptibles-Infectados-Recuperados) usando Python, Pygame y las ecuaciones diferenciales matemáticas que gobiernan la propagación de enfermedades infecciosas.

## Características Principales

### Modelo Matemático SIR

- **Ecuaciones diferenciales**: Implementa las ecuaciones clásicas del modelo SIR
  - dS/dt = -β*S*I/N (Susceptibles)
  - dI/dt = β*S*I/N - γ\*I (Infectados)
  - dR/dt = γ\*I (Recuperados)
- **Número básico de reproducción R0**: Calcula automáticamente R0 = β/γ
- **Período de incubación**: Simula individuos en estado de incubación

### Simulación Visual Interactiva

- **Individuos animados**: Cada persona se mueve por el espacio de simulación
- **Estados visuales**: Colores diferenciados para cada estado epidemiológico
- **Tiempo real**: Visualización en tiempo real de la propagación

### Parámetros Configurables

- **Población**: Tamaño de la población (100-3000 individuos)
- **Tasa de transmisión**: Probabilidad de contagio por contacto
- **Tasa de recuperación**: Velocidad de recuperación de infectados
- **Período de incubación**: Días entre infección y manifestación

### Medidas de Control Implementadas

1. **Distanciamiento Social**: Reduce la movilidad y probabilidad de contagio
2. **Confinamiento**: Aísla a los infectados en área separada
3. **Vacunación**: Inmuniza gradualmente a la población susceptible

### Visualizaciones

- **Gráfico temporal**: Evolución de S, I, R a lo largo del tiempo
- **Estadísticas en tiempo real**: Contadores actualizados constantemente
- **Indicador R0**: Muestra si la epidemia crecerá o se extinguirá

## Instalación

1. Clona o descarga el proyecto
2. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Uso

### Ejecutar la simulación:

```bash
python main.py
```

### Controles de la Interfaz:

#### Parámetros Iniciales:

- **Población**: Ajusta el número total de individuos
- **Tasa de Transmisión**: Controla qué tan contagiosa es la enfermedad
- **Tasa de Recuperación**: Controla qué tan rápido se recuperan los infectados
- **Incubación**: Días que tarda en manifestarse la infección

#### Medidas de Control:

- **Distanciamiento Social**: Reduce la movilidad al 30%
- **Confinamiento**: Mueve infectados a área aislada
- **Vacunación**: Inmuniza población susceptible gradualmente

#### Controles de Simulación:

- **Iniciar**: Comienza la simulación con parámetros actuales
- **Pausar/Reanudar**: Pausa o reanuda la simulación
- **Reiniciar**: Vuelve al estado inicial

## Interpretación de Resultados

### Colores de los Individuos:

- 🟢 **Verde**: Susceptibles (pueden infectarse)
- 🔴 **Rojo**: Infectados (contagian a otros)
- ⚫ **Gris**: Recuperados (inmunes)
- 🟠 **Naranja**: Incubando (infectados sin síntomas)
- 🔵 **Azul**: Vacunados (inmunes)

### Métricas Importantes:

- **R0 > 1**: La epidemia crecerá exponencialmente
- **R0 < 1**: La epidemia se extinguirá naturalmente
- **R0 = 1**: Punto crítico de equilibrio

### Análisis de Escenarios:

1. **Sin medidas**: Observa la curva natural de la epidemia
2. **Con distanciamiento**: Ve cómo se aplana la curva
3. **Con vacunación**: Analiza el efecto de la inmunización
4. **Combinado**: Prueba múltiples medidas simultáneamente

## Estructura del Proyecto

```
Pandemic_Simulation/
├── main.py              # Interfaz principal con Pygame
├── sir_simulation.py    # Lógica del modelo SIR
├── individual.py        # Clase Individual con estados
├── visualizer.py        # Gráficos con matplotlib
├── math_utils.py        # Utilidades matemáticas avanzadas
├── requirements.txt    # Dependencias del proyecto
└── README.md          # Este archivo
```

## Fundamentos Matemáticos

### Ecuaciones del Modelo SIR:

El modelo se basa en un sistema de ecuaciones diferenciales ordinarias:

- **β (beta)**: Tasa de transmisión = (tasa de contacto) × (probabilidad de transmisión)
- **γ (gamma)**: Tasa de recuperación = 1/(período infeccioso)
- **R0**: Número básico de reproducción = β/γ

## Ejemplos de Uso Educativo

1. **Comparar enfermedades**: Ajusta β y γ para simular COVID-19 vs gripe
2. **Efectividad de medidas**: Compara escenarios con/sin intervenciones
3. **Planificación de salud pública**: Estima picos de demanda hospitalaria
4. **Estrategias de vacunación**: Optimiza tasas y timing de vacunación

## Limitaciones

- Modelo simplificado (no considera demografia, movilidad compleja, etc.)
- Sin factores estacionales o mutaciones del patógeno
- Inmunidad permanente (en realidad puede disminuir con el tiempo)

## Extensiones Posibles

- Red de contactos más realista
- Factores geográficos y movilidad
- Variantes del patógeno
- Pérdida de inmunidad con el tiempo
