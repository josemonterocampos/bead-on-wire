import matplotlib.pyplot as plt

from src.simulation import run_simulation
from src.energy import total_energy

from src.integrators import (
    euler_step,
    euler_cromer_step,
    rk4_step
)

from src.curves import (
    tanh_curve_prime,
    tanh_curve_second
)

# ==========================================
# Euler
# ==========================================

t, x, vx, ax = run_simulation(
    x0=-1.5,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=tanh_curve_prime,
    curve_second=tanh_curve_second,
    integrator=euler_step
)

E_euler = total_energy(x, vx)

# ==========================================
# Euler-Cromer
# ==========================================

t2, x2, vx2, ax2 = run_simulation(
    x0=-1.5,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=tanh_curve_prime,
    curve_second=tanh_curve_second,
    integrator=euler_cromer_step
)

E_ec = total_energy(x2, vx2)

# ==========================================
# RK4
# ==========================================

t3, x3, vx3, ax3 = run_simulation(
    x0=-1.5,
    vx0=0.0,
    dt=0.001,
    tmax=5.0,
    curve_prime=tanh_curve_prime,
    curve_second=tanh_curve_second,
    integrator=rk4_step
)

E_rk4 = total_energy(x3, vx3)

# ==========================================
# Gráfica
# ==========================================

plt.figure(figsize=(8, 5))

plt.plot(
    t,
    E_euler,
    label="Euler"
)

plt.plot(
    t2,
    E_ec,
    label="Euler-Cromer"
)

plt.plot(
    t3,
    E_rk4,
    label="RK4"
)

plt.xlabel("Tiempo (s)")
plt.ylabel("Energía total (J)")

plt.title("Comparación de integradores")

plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "results/figures/integrator_comparison.png",
    dpi=300
)

plt.close()

# ==========================================
# Métricas
# ==========================================

error_euler = abs(
    E_euler[-1] - E_euler[0]
) / abs(E_euler[0])

error_ec = abs(
    E_ec[-1] - E_ec[0]
) / abs(E_ec[0])

error_rk4 = abs(
    E_rk4[-1] - E_rk4[0]
) / abs(E_rk4[0])

print()
print("Euler")
print("Error relativo =", error_euler)

print()
print("Euler-Cromer")
print("Error relativo =", error_ec)

print()
print("RK4")
print("Error relativo =", error_rk4)

print()
print("Figura guardada.")