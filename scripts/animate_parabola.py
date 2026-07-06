from src.simulation import run_simulation

from src.curves import (
    parabola_curve,
    parabola_curve_prime,
    parabola_curve_second
)

from src.animation import animate_motion


t, x, vx, ax = run_simulation(
    x0=-0.8,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=parabola_curve_prime,
    curve_second=parabola_curve_second
)

t_anim = t[::20]
x_anim = x[::20]
vx_anim = vx[::20]

animate_motion(
    t_anim,
    x_anim,
    vx_anim,
    parabola_curve,
    parabola_curve_prime,
    parabola_curve_second,
    filename="results/animations/parabola.gif",
    curve_name="Parábola"
)