import numpy as np

from src.velocity import speed

def speed(x, vx, curve_prime):

    yp = curve_prime(x)

    return np.abs(vx) * np.sqrt(1 + yp**2)


def normal_force(
    x,
    vx,
    curve_prime,
    curve_second,
    mass=1.0,
    g=9.81
):

    yp = curve_prime(x)
    ypp = curve_second(x)

    theta = np.arctan(yp)

    curvature = ypp / (1 + yp**2)**1.5

    v = speed(
        x,
        vx,
        curve_prime
    )

    N = mass * (
        g*np.cos(theta)
        + v**2 * curvature
    )

    return N