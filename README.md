# Proyecto Módulo 3: Simulación Estocástica en Máquina de Galton

## Índice
- [Descripción](#descripción)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Uso](#uso)
- [Funciones](#funciones)
- [Reflexión](#reflexión)
- [English Summary](#english-summary)

---

## Descripción

Este proyecto simula el comportamiento estocástico de 3000 canicas en una máquina de Galton de 12 niveles. Cada canica toma decisiones aleatorias (izquierda o derecha) en cada nivel, y se contabiliza cuántas veces gira a la derecha para determinar su contenedor final (0 a 12).

La simulación incluye:
- Lógica modular para trayectoria individual.
- Validación intermedia de resultados.
- Visualización gráfica mediante histograma.
- Estilo reproducible y documentación consistente.

---

## Requisitos

- Python 3.10 o superior  
- matplotlib

---

## Instalación

Pasos para ejecutar el proyecto localmente:

```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/proyectoM3.git

# Entrar al directorio
cd proyectoM3

# (Opcional) Crear y activar un entorno virtual
python3 -m venv .venv
source .venv/bin/activate

# Instalar dependencias
pip install matplotlib
```

---

## Uso

Para ejecutar el script principal:

```bash
python Ailton_Peralta_proyectoM3.py
```

Este comando simula 3000 canicas, imprime la distribución por contenedor, realiza una validación individual y muestra el histograma.

---

## Funciones

### `simulate_ball() -> int`
```python
"""
Simulates the trajectory of a ball through 12 levels.
Returns the number of right turns (0 to 12).
"""
```

### `plot_histogram(data: list) -> None`
```python
"""
Plots a histogram showing the distribution of balls.
Uses reproducible style and clear labeling.
"""
```

### `main() -> None`
```python
"""
Coordinates the full simulation: initializes containers,
simulates 3000 balls, prints results, validates one ball,
and generates the graphical output.
"""
```

---

## Reflexión

Este proyecto consolida aprendizajes previos de simulación y visualización (IMC, proyectoM2), aplicando validación modular y control de rango sin ajustes artificiales. La documentación sigue un estilo unificado con docstrings y comentarios internos, lo que facilita la reproducibilidad y el mantenimiento.

La experiencia reforzó la importancia de validar cada paso antes de avanzar, y de estructurar el código con claridad funcional. La visualización gráfica permite interpretar los resultados de forma intuitiva, y el enfoque modular abre la puerta a futuras extensiones como simulaciones comparativas o ajustes dinámicos de parámetros.

---

## English Summary

This project simulates the stochastic behavior of 3000 balls in a 12-level Galton machine. Each ball randomly chooses left or right at each level, and the number of right turns determines its final container (0 to 12).

The simulation includes:
- Modular logic for individual trajectories  
- Intermediate result validation  
- Graphical visualization via histogram  
- Reproducible style and consistent documentation

It consolidates previous learnings in simulation and visualization, emphasizing step-by-step validation and modular structure. The graphical output enables intuitive interpretation, and the modular design allows future extensions such as comparative simulations or dynamic parameter adjustments.

---
