import numpy as np
import matplotlib.pyplot as plt


def plot_trajectory(
    x,
    curve_function,
    curve_name="Curva",
    filename="trajectory.png"
):

    # Trayectoria recorrida
    y = curve_function(x)

    # Curva completa
    xmin = min(x) - 1
    xmax = max(x) + 1

    x_track = np.linspace(xmin, xmax, 1000)
    y_track = curve_function(x_track)

    plt.figure(figsize=(8, 5))

    plt.plot(
        x_track,
        y_track,
        label="Pista"
    )

    plt.plot(
        x,
        y,
        linewidth=3,
        label="Trayectoria"
    )

    plt.xlabel("x (m)")
    plt.ylabel("y (m)")

    plt.title(f"Movimiento sobre {curve_name}")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        f"results/figures/{filename}",
        dpi=300
    )

    plt.close()