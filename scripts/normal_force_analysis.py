import matplotlib.pyplot as plt

from src.simulation import run_simulation
from src.normal_force import normal_force
from src.curves import (
    tanh_curve_prime,
    tanh_curve_second
)

t, x, vx, ax = t, x, vx, ax = run_simulation(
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

print("N mínima =", N.min())
print("N máxima =", N.max())

plt.figure(figsize=(8,5))

plt.plot(t, N)

plt.xlabel("Tiempo (s)")
plt.ylabel("Fuerza normal (N)")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "results/figures/normal_force.png",
    dpi=300
)

plt.close()

print("Figura guardada.")