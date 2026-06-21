import matplotlib.pyplot as plt

from src.simulation import run_simulation
from src.integrators import rk4_step

from src.curves import (
    tanh_curve_prime,
    tanh_curve_second
)

from src.energy import (
    kinetic_energy,
    potential_energy,
    total_energy
)

t, x, vx, ax = run_simulation(
    x0=-1.5,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=tanh_curve_prime,
    curve_second=tanh_curve_second,
    integrator=rk4_step
)

K = kinetic_energy(x, vx)
U = potential_energy(x)
E = total_energy(x, vx)

print("E inicial =", E[0])
print("E final   =", E[-1])

error = abs(E[-1] - E[0]) / abs(E[0])

print("Error relativo =", error)

plt.figure(figsize=(8,5))

plt.plot(t, K, label="K")
plt.plot(t, U, label="U")
plt.plot(t, E, label="E")

plt.xlabel("Tiempo (s)")
plt.ylabel("Energía (J)")

plt.title("Conservación de energía usando RK4")

plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "results/figures/rk4_energy.png",
    dpi=300
)

plt.close()

print("Figura guardada.")