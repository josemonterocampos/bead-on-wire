import numpy as np

from src.simulation import run_simulation

from src.curves import (
    tanh_curve_prime,
    tanh_curve_second
)


def test_no_nan():

    t, x, vx, ax = run_simulation(
        x0=-1.5,
        vx0=0.0,
        dt=0.001,
        tmax=5.0,
        curve_prime=tanh_curve_prime,
        curve_second=tanh_curve_second
    )

    assert not np.isnan(x).any()
    assert not np.isnan(vx).any()
    assert not np.isnan(ax).any()


def test_shapes():

    t, x, vx, ax = run_simulation(
        x0=-1.5,
        vx0=0.0,
        dt=0.001,
        tmax=5.0,
        curve_prime=tanh_curve_prime,
        curve_second=tanh_curve_second
    )

    assert len(t) == len(x)
    assert len(x) == len(vx)
    assert len(vx) == len(ax)