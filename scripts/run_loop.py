import matplotlib.pyplot as plt

from src.simulation import run_simulation

from src.curves import (
    loop_curve,
    loop_curve_prime,
    loop_curve_second
)

R = 1.0

t, x, vx, ax = run_simulation(
    x0=-0.8,
    vx0=0.0,
    dt=0.001,
    tmax=10.0,
    curve_prime=loop_curve_prime,
    curve_second=loop_curve_second
)

y = loop_curve(x, R)

plt.figure(figsize=(6,6))

xtrack = []
ytrack = []

import numpy as np

xtrack = np.linspace(-0.99*R, 0.99*R, 1000)
ytrack = loop_curve(xtrack, R)

plt.plot(
    xtrack,
    ytrack,
    label="Pista"
)

plt.plot(
    x,
    y,
    linewidth=3,
    label="Trayectoria"
)

plt.axis("equal")

plt.xlabel("x (m)")
plt.ylabel("y (m)")

plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "results/figures/trajectory_motion.png",
    dpi=300
)

plt.show()
