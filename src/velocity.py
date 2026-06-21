import numpy as np


def speed(x, vx, curve_prime):

    yp = curve_prime(x)

    return np.abs(vx) * np.sqrt(1.0 + yp**2)