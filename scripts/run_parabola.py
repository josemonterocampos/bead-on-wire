from src.simulation import run_simulation

from src.curves import (
    parabola_curve,
    parabola_curve_prime,
    parabola_curve_second
)

from src.visualization import plot_trajectory


t, x, vx, ax = run_simulation(
    x0=-0.8,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=parabola_curve_prime,
    curve_second=parabola_curve_second
)

plot_trajectory(
    x,
    parabola_curve,
    curve_name="y = x²",
    filename="trajectory_parabola.png"
)
