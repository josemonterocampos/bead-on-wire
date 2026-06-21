from src.simulation import run_simulation

from src.curves import (
    sine_curve,
    sine_curve_prime,
    sine_curve_second
)

from src.visualization import plot_trajectory


t, x, vx, ax = run_simulation(
    x0=-1.0,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=sine_curve_prime,
    curve_second=sine_curve_second
)

plot_trajectory(
    x,
    sine_curve,
    curve_name="y = sin(x)",
    filename="trajectory_sine.png"
)
