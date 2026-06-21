# Bead-on-Wire

Simulación computacional del movimiento de una partícula puntual confinada a una trayectoria bidimensional arbitraria mediante integración numérica de las ecuaciones de movimiento derivadas de la segunda ley de Newton.

Este proyecto fue desarrollado como parte del curso de Física Computacional de la Universidad de Costa Rica y está inspirado en el artículo:

> Bensky, T. J. *The Motion of a Bead on a Curved Wire*. American Journal of Physics.

---

# Descripción

Se estudia la dinámica de una partícula de masa (m) que se mueve sin fricción sobre una trayectoria fija descrita por una función univaluada

[
y=f(x)
]

La restricción geométrica reduce el problema a una única coordenada independiente (x(t)), mientras que la gravedad actúa verticalmente.

A partir de la segunda ley de Newton se derivan las ecuaciones de movimiento y se resuelven mediante distintos esquemas de integración numérica.

---

# Características

* Ecuaciones de movimiento para curvas arbitrarias (y=f(x))
* Integrador de Euler
* Integrador de Euler-Cromer
* Integrador Runge-Kutta de cuarto orden (RK4)
* Cálculo de energía cinética
* Cálculo de energía potencial
* Cálculo de energía mecánica total
* Cálculo de rapidez sobre la trayectoria
* Cálculo de fuerza normal
* Conservación de energía
* Comparación de integradores
* Estudio de distintas geometrías
* Simulación de un loop semicircular
* Determinación numérica de velocidad crítica
* Generación de animaciones GIF
* Pruebas unitarias con Pytest

---

# Estructura del proyecto

```text
bead-on-wire/
│
├── src/
│   ├── animation.py
│   ├── curves.py
│   ├── dynamics.py
│   ├── energy.py
│   ├── integrators.py
│   ├── normal_force.py
│   ├── simulation.py
│   ├── velocity.py
│   ├── visualization.py
│   └── __init__.py
│
├── scripts/
│   ├── animate_parabola.py
│   ├── animate_sine.py
│   ├── animate_tanh.py
│   ├── compare_integrators.py
│   ├── critical_velocity.py
│   ├── energy_analysis.py
│   ├── normal_force_analysis.py
│   ├── plot_loop.py
│   ├── rk4_analysis.py
│   ├── run_loop.py
│   ├── run_parabola.py
│   ├── run_sine.py
│   ├── run_tanh.py
│   └── velocity_analysis.py
│
├── tests/
│   ├── test_energy.py
│   ├── test_normal_force.py
│   └── test_simulation.py
│
├── results/
│   ├── figures/
│   └── animations/
│
├── requirements.txt
└── README.md
```

---

# Curvas implementadas

## Curva hiperbólica

[
y(x)=1+\tanh(x)
]

Utilizada como caso principal de estudio debido a su variación suave de curvatura.

---

## Parábola

[
y(x)=x^2
]

Permite analizar el efecto de una curvatura creciente.

---

## Curva sinusoidal

[
y(x)=\sin(x)
]

Presenta regiones alternadas de curvatura positiva y negativa.

---

## Loop semicircular

[
y(x)=R-\sqrt{R^2-x^2}
]

Utilizado para estudiar condiciones de pérdida de contacto y velocidad crítica.

---

# Instalación

Clonar el repositorio:

```bash
git clone <url-del-repositorio>
cd bead-on-wire
```

Crear un entorno virtual:

```bash
python -m venv venv
```

Activar el entorno:

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

# Dependencias

```text
numpy
matplotlib
pytest
pillow
```

---

# Ejecución de simulaciones

## Curva hiperbólica

```bash
python -m scripts.run_tanh
```

Genera:

```text
results/figures/trajectory_tanh.png
```

---

## Parábola

```bash
python -m scripts.run_parabola
```

Genera:

```text
results/figures/trajectory_parabola.png
```

---

## Curva sinusoidal

```bash
python -m scripts.run_sine
```

Genera:

```text
results/figures/trajectory_sine.png
```

---

## Loop semicircular

```bash
python -m scripts.run_loop
```

Genera:

```text
results/figures/trajectory_motion.png
```

---

# Análisis físicos

## Conservación de energía

```bash
python -m scripts.energy_analysis
```

Calcula:

* Energía cinética
* Energía potencial
* Energía mecánica total
* Error relativo de energía

---

## Rapidez

```bash
python -m scripts.velocity_analysis
```

Calcula:

* Rapidez mínima
* Rapidez máxima
* Rapidez final

---

## Fuerza normal

```bash
python -m scripts.normal_force_analysis
```

Calcula la fuerza normal ejercida por la trayectoria durante toda la simulación.

---

# Comparación de integradores

```bash
python -m scripts.compare_integrators
```

Compara:

* Euler
* Euler-Cromer
* RK4

mediante la evolución de la energía mecánica.

---

# Evaluación de RK4

```bash
python -m scripts.rk4_analysis
```

Analiza la deriva energética asociada al método RK4.

---

# Geometría del loop

```bash
python -m scripts.plot_loop
```

Genera:

```text
results/figures/loop_geometry.png
```

---

# Velocidad crítica

```bash
python -m scripts.critical_velocity
```

Realiza un barrido de velocidades iniciales para determinar la condición de pérdida de contacto.

Resultado obtenido:

[
v_c \approx 1.94\ \text{m/s}
]

---

# Animaciones

## Curva hiperbólica

```bash
python -m scripts.animate_tanh
```

---

## Parábola

```bash
python -m scripts.animate_parabola
```

---

## Curva sinusoidal

```bash
python -m scripts.animate_sine
```

Las animaciones muestran:

* Tiempo de simulación
* Posición horizontal
* Velocidad horizontal

Los archivos GIF se almacenan en:

```text
results/animations/
```

---

# Pruebas

Ejecutar todas las pruebas:

```bash
pytest
```

Salida esperada:

```text
4 passed
```

---

# Archivos generados

## Figuras

* trajectory_tanh.png
* trajectory_parabola.png
* trajectory_sine.png
* trajectory_motion.png
* energy_analysis.png
* velocity_analysis.png
* normal_force_analysis.png
* integrator_comparison.png
* loop_geometry.png

## Animaciones

* tanh_animation.gif
* parabola_animation.gif
* sine_animation.gif

---

# Resultados principales

* Implementación de las ecuaciones de movimiento para trayectorias arbitrarias.
* Conservación adecuada de la energía mecánica.
* Comparación entre Euler, Euler-Cromer y RK4.
* Estudio de la influencia de la geometría sobre la dinámica.
* Determinación numérica de la fuerza normal.
* Estimación de la velocidad crítica para un loop semicircular.
* Generación de trayectorias y animaciones para distintas geometrías.

---

# Autores

* Nicholas Alexander Snodgrass Masis — C07538
* Adrián Esteban Boza Castillo — C11185
* José Ricardo Montero Campos — C05005

Curso de Física Computacional
Escuela de Física
Universidad de Costa Rica
