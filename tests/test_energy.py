import numpy as np

from src.simulation import run_simulation
from src.energy import total_energy

from src.curves import (
    tanh_curve_prime,
    tanh_curve_second
)


def test_energy_is_finite():

    t, x, vx, ax = run_simulation(
        x0=-1.5,
        vx0=0.0,
        dt=0.001,
        tmax=5.0,
        curve_prime=tanh_curve_prime,
        curve_second=tanh_curve_second
    )

    E = total_energy(x, vx)

    assert np.isfinite(E).all()