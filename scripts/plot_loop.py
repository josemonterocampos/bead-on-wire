from src.simulation import run_simulation

from src.curves import (
    loop_curve,
    loop_curve_prime,
    loop_curve_second
)

from src.animation import animate_motion


R = 1.0

t, x, vx, ax = run_simulation(
    x0=-0.8,
    vx0=0.0,
    dt=0.001,
    tmax=10.0,
    curve_prime=loop_curve_prime,
    curve_second=loop_curve_second
)

t_anim = t[::20]
x_anim = x[::20]
vx_anim = vx[::20]

animate_motion(
    t_anim,
    x_anim,
    vx_anim,
    loop_curve,
    loop_curve_prime,
    loop_curve_second,
    filename="results/animations/loop.gif",
    curve_name="Loop semicircular"
)