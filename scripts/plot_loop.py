import numpy as np
import matplotlib.pyplot as plt

from src.curves import loop_curve

R = 1.0

x = np.linspace(
    -0.99*R,
    0.99*R,
    1000
)

y = loop_curve(x, R)

plt.figure(figsize=(6,6))

plt.plot(x, y)

plt.axis("equal")
plt.grid(True)

plt.xlabel("x (m)")
plt.ylabel("y (m)")

plt.savefig(
    "results/figures/loop_geometry.png",
    dpi=300
)

plt.show()