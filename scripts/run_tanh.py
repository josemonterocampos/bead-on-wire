from src.simulation import run_simulation

from src.curves import (
    tanh_curve,
    tanh_curve_prime,
    tanh_curve_second
)

from src.visualization import plot_trajectory

t, x, vx, ax = run_simulation(
    x0=-1.5,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=tanh_curve_prime,
    curve_second=tanh_curve_second
)

plot_trajectory(
    x,
    tanh_curve,
    curve_name="y = 1 + tanh(x)",
    filename="trajectory_tanh.png"
)

