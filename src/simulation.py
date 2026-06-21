import numpy as np

from src.dynamics import acceleration_x
from src.integrators import (
    euler_step,
    rk4_step
)


def run_simulation(
    x0,
    vx0,
    dt,
    tmax,
    curve_prime,
    curve_second,
    integrator=euler_step
):

    nsteps = int(tmax / dt)

    t = np.linspace(0, tmax, nsteps)

    x = np.zeros(nsteps)
    vx = np.zeros(nsteps)
    ax = np.zeros(nsteps)

    x[0] = x0
    vx[0] = vx0

    for i in range(nsteps - 1):

        ax[i] = acceleration_x(
            x[i],
            vx[i],
            curve_prime,
            curve_second
        )

        # RK4 necesita la función de aceleración
        if integrator == rk4_step:

            x[i+1], vx[i+1] = rk4_step(
                x[i],
                vx[i],
                dt,
                acceleration_x,
                curve_prime,
                curve_second
            )

        # Euler y Euler-Cromer usan ax ya calculada
        else:

            x[i+1], vx[i+1] = integrator(
                x[i],
                vx[i],
                ax[i],
                dt
            )

    ax[-1] = acceleration_x(
        x[-1],
        vx[-1],
        curve_prime,
        curve_second
    )

    return t, x, vx, ax