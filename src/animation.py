import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation


def animate_motion(
    t,
    x,
    vx,
    curve_function,
    filename="results/animations/animation.gif"
):

    y = curve_function(x)

    xmin = min(x) - 1
    xmax = max(x) + 1

    x_track = np.linspace(
        xmin,
        xmax,
        1000
    )

    y_track = curve_function(x_track)

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    # Curva completa
    ax.plot(
        x_track,
        y_track,
        lw=2,
        label="Pista"
    )

    # Partícula
    particle, = ax.plot(
        [],
        [],
        "ro",
        markersize=8,
        label="Partícula"
    )

    # Texto informativo
    info_text = ax.text(
        0.02,
        0.95,
        "",
        transform=ax.transAxes,
        verticalalignment="top",
        bbox=dict(
            facecolor="white",
            alpha=0.8
        )
    )

    ax.set_xlim(
        xmin,
        xmax
    )

    ax.set_ylim(
        np.min(y_track) - 0.2,
        np.max(y_track) + 0.2
    )

    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")

    ax.grid(True)

    ax.legend()

    def update(frame):

        particle.set_data(
            [x[frame]],
            [y[frame]]
        )

        info_text.set_text(
            f"t = {t[frame]:.2f} s\n"
            f"x = {x[frame]:.3f} m\n"
            f"vx = {vx[frame]:.3f} m/s"
        )

        return particle, info_text

    animation = FuncAnimation(
        fig,
        update,
        frames=len(x),
        interval=20,
        blit=True
    )

    animation.save(
        filename,
        writer="pillow",
        fps=30
    )

    plt.close()

    print(f"GIF guardado en: {filename}")