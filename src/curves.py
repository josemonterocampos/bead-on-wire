import numpy as np


def tanh_curve(x):
    """
    y(x) = 1 + tanh(x)
    """
    return 1.0 + np.tanh(x)


def tanh_curve_prime(x):
    """
    y'(x)
    """
    return 1.0 / np.cosh(x)**2


def tanh_curve_second(x):
    """
    y''(x)
    """
    return -2.0 * np.tanh(x) / np.cosh(x)**2

def loop_curve(x, R=1.0):
    """
    Semicírculo inferior.
    """
    return R - np.sqrt(R**2 - x**2)


def loop_curve_prime(x, R=1.0):
    """
    dy/dx
    """
    return x / np.sqrt(R**2 - x**2)


def loop_curve_second(x, R=1.0):
    """
    d²y/dx²
    """
    return R**2 / (R**2 - x**2)**(3/2)

# ==========================================
# PARÁBOLA
# y = x²
# ==========================================

def parabola_curve(x):

    return x**2


def parabola_curve_prime(x):

    return 2*x


def parabola_curve_second(x):

    return 2*np.ones_like(x)

# ==========================================
# SENOIDAL
# y = sin(x)
# ==========================================

def sine_curve(x):

    return np.sin(x)


def sine_curve_prime(x):

    return np.cos(x)


def sine_curve_second(x):

    return -np.sin(x)