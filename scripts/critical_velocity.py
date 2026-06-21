import numpy as np

from src.simulation import run_simulation

from src.curves import (
    loop_curve_prime,
    loop_curve_second
)

from src.normal_force import normal_force


velocities = np.linspace(
    1.75,
    2.00,
    11
)

for v0 in velocities:

    t, x, vx, ax = run_simulation(
        x0=-0.8,
        vx0=v0,
        dt=0.001,
        tmax=5.0,
        curve_prime=loop_curve_prime,
        curve_second=loop_curve_second
    )

    N = normal_force(
        x,
        vx,
        loop_curve_prime,
        loop_curve_second
    )
    
    if np.min(N) <= 0:
        print(
            f"Contacto perdido para v0 = {v0:.3f} m/s"
        )
        break


    print(
        f"v0 = {v0:.2f} m/s",
        f"Nmin = {np.min(N):.3f} N"
    )