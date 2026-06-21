import numpy as np
import matplotlib.pyplot as plt

from src.simulation import run_simulation
from src.velocity import speed

from src.curves import (
    tanh_curve_prime,
    tanh_curve_second
)

t, x, vx, ax = run_simulation(
    x0=-1.5,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=tanh_curve_prime,
    curve_second=tanh_curve_second
)

v = speed(
    x,
    vx,
    tanh_curve_prime
)

print("v mínima =", np.min(v))
print("v máxima =", np.max(v))
print("v final  =", v[-1])

plt.figure(figsize=(8,5))

plt.plot(
    t,
    v,
    linewidth=2
)

plt.xlabel("Tiempo (s)")
plt.ylabel("Rapidez (m/s)")

plt.title("Rapidez de la partícula")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "results/figures/velocity.png",
    dpi=300
)

plt.close()

print("Figura guardada.")