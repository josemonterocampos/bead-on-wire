import numpy as np

from src.curves import (
    tanh_curve,
    tanh_curve_prime
)


def kinetic_energy(x, vx, mass=1.0):

    yp = tanh_curve_prime(x)

    v2 = vx**2 * (1.0 + yp**2)

    return 0.5 * mass * v2


def potential_energy(x, mass=1.0, g=9.81):

    y = tanh_curve(x)

    return mass * g * y


def total_energy(x, vx, mass=1.0, g=9.81):

    return (
        kinetic_energy(x, vx, mass)
        + potential_energy(x, mass, g)
    )