import numpy as np

from src.simulation import run_simulation
from src.normal_force import normal_force

from src.curves import (
    tanh_curve_prime,
    tanh_curve_second
)


def test_normal_force_finite():

    t, x, vx, ax = run_simulation(
        x0=-1.5,
        vx0=0.0,
        dt=0.001,
        tmax=5.0,
        curve_prime=tanh_curve_prime,
        curve_second=tanh_curve_second
    )

    N = normal_force(
        x,
        vx,
        tanh_curve_prime,
        tanh_curve_second
    )

    assert np.isfinite(N).all()