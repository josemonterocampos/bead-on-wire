from src.simulation import run_simulation

from src.curves import (
    sine_curve,
    sine_curve_prime,
    sine_curve_second
)

from src.animation import animate_motion


t, x, vx, ax = run_simulation(
    x0=-1.0,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=sine_curve_prime,
    curve_second=sine_curve_second
)

t_anim = t[::20]
x_anim = x[::20]
vx_anim = vx[::20]

animate_motion(
    t_anim,
    x_anim,
    vx_anim,
    sine_curve,
    sine_curve_prime,
    sine_curve_second,
    filename="results/animations/sine.gif",
    curve_name="Curva sinusoidal"
)