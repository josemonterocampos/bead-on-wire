import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyArrowPatch

from src.velocity import speed
from src.normal_force import normal_force


def animate_motion(
    t,
    x,
    vx,
    curve_function,
    curve_prime,
    curve_second,
    filename="results/animations/animation.gif",
    curve_name="Curva",
    mass=1.0,
    g=9.81
):

    # ==========================================================
    # Preparación de datos
    # ==========================================================

    # Trayectoria recorrida
    y = curve_function(x)

    # Rapidez sobre la trayectoria
    v = speed(
        x,
        vx,
        curve_prime
    )

    # Fuerza normal
    N = normal_force(
        x,
        vx,
        curve_prime,
        curve_second,
        mass=mass,
        g=g
    )

    # ==========================================================
    # Construcción de la pista completa
    # ==========================================================

    xmin = np.min(x) - 1.0
    xmax = np.max(x) + 1.0

    x_track = np.linspace(
        xmin,
        xmax,
        1000
    )

    y_track = curve_function(x_track)

    # ==========================================================
    # Límites de la figura
    # ==========================================================

    ymin = np.min(y_track)
    ymax = np.max(y_track)

    # ==========================================================
    # Escalas gráficas
    # ==========================================================

    # Longitud base de las flechas
    arrow_scale = 0.35

    # Escala para el vector velocidad
    vmax = np.max(v)

    if vmax == 0:
        vmax = 1.0

    # Escala para la fuerza normal
    Nmax = np.max(np.abs(N))

    if Nmax == 0:
        Nmax = 1.0
    # ==========================================================
    # Crear figura
    # ==========================================================

    fig, ax = plt.subplots(figsize=(12,8), dpi=150)
    
    fig.subplots_adjust(
        left=0.08,
        right=0.98,
        bottom=0.10,
        top=0.90
    )

    # ==========================================================
    # Dibujar la pista
    # ==========================================================

    ax.plot(
        x_track,
        y_track,
        color="black",
        linewidth=2.0,
        label="Trayectoria"
    )

    # ==========================================================
    # Crear la partícula
    # ==========================================================

    particle, = ax.plot(
        [],
        [],
        "o",
        color="red",
        markersize=8,
        zorder=10,
        label="Partícula"
    )

    # ==========================================================
    # Crear las flechas
    # ==========================================================

    weight_arrow = FancyArrowPatch(
        (0, 0),
        (0, 0),
        color="red",
        arrowstyle="-|>",
        mutation_scale=15,
        linewidth=2,
        zorder=9
    )

    velocity_arrow = FancyArrowPatch(
        (0, 0),
        (0, 0),
        color="royalblue",
        arrowstyle="-|>",
        mutation_scale=15,
        linewidth=2,
        zorder=9
    )

    tangent_arrow = FancyArrowPatch(
        (0, 0),
        (0, 0),
        color="darkorange",
        arrowstyle="-|>",
        mutation_scale=15,
        linewidth=2,
        linestyle="--",
        zorder=8
    )

    normal_arrow = FancyArrowPatch(
        (0, 0),
        (0, 0),
        color="green",
        arrowstyle="-|>",
        mutation_scale=15,
        linewidth=2,
        zorder=9
    )

    # ==========================================================
    # Agregar las flechas a la figura
    # ==========================================================

    ax.add_patch(weight_arrow)
    ax.add_patch(velocity_arrow)
    ax.add_patch(tangent_arrow)
    ax.add_patch(normal_arrow)

    # ==========================================================
    # Configuración de los ejes
    # ==========================================================

    ax.set_xlim(
        xmin,
        xmax
    )

    ax.set_ylim(
        ymin - 0.4,
        ymax + 0.4
    )

    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")

    ax.set_title(f"Movimiento sobre: {curve_name}")

    ax.set_aspect("equal")

    ax.grid(True)

    # ==========================================================
    # Panel de información
    # ==========================================================

    info_text = ax.text(
        0.02,
        0.98,
        "",
        transform=ax.transAxes,
        fontsize=10,
        verticalalignment="top",
        bbox=dict(
            facecolor="white",
            edgecolor="black",
            alpha=0.85,
            boxstyle="round"
        )
    )

    vector_legend = ax.text(

            0.73,
            0.98,

            "Vectores\n\n"

            "Rojo   : Peso\n"

            "Verde  : Normal\n"

            "Azul   : Velocidad\n"

            "Naranja: Tangente",

            transform=ax.transAxes,

            fontsize=10,

            va="top",

            bbox=dict(

                facecolor="white",

                edgecolor="black",

                alpha=0.85,

                boxstyle="round"
            )
    )

    # ==========================================================
    # Actualización de cada frame
    # ==========================================================

    def update(frame):

        # ------------------------------------------------------
        # Posición actual
        # ------------------------------------------------------

        xi = x[frame]
        yi = y[frame]

        particle.set_data([xi], [yi])

        # ------------------------------------------------------
        # Geometría local
        # ------------------------------------------------------

        yp = curve_prime(xi)
        ypp = curve_second(xi)

        # Vector tangente unitario
        tangent = np.array([1.0, yp])
        tangent /= np.linalg.norm(tangent)

        # Vector normal unitario
        normal = np.sign(ypp) * np.array([-yp,1.0])
        normal /= np.linalg.norm(normal)

        # Dirección de avance
        direction = np.sign(vx[frame])

        if direction == 0:
            direction = 1.0

        # ------------------------------------------------------
        # Longitudes gráficas
        # ------------------------------------------------------

        vel_length = arrow_scale * (
            0.25 + 0.75*v[frame]/vmax
        )

        normal_length = arrow_scale * (
            0.25 + 0.75*abs(N[frame])/Nmax
        )

        tangent_length = 0.30

        weight_length = 0.30

        # ------------------------------------------------------
        # Peso
        # ------------------------------------------------------

        weight_arrow.set_positions(
            (xi, yi),
            (xi, yi - weight_length)
        )

        # ------------------------------------------------------
        # Velocidad
        # ------------------------------------------------------

        velocity_arrow.set_positions(
            (xi, yi),
            (
                xi + direction * vel_length * tangent[0],
                yi + direction * vel_length * tangent[1]
            )
        )

        # ------------------------------------------------------
        # Tangente
        # ------------------------------------------------------

        tangent_arrow.set_positions(
            (xi, yi),
            (
                xi + tangent_length * tangent[0],
                yi + tangent_length * tangent[1]
            )
        )

        # ------------------------------------------------------
        # Normal
        # ------------------------------------------------------

        normal_arrow.set_positions(
            (xi, yi),
            (
                xi + normal_length * normal[0],
                yi + normal_length * normal[1]
            )
        )

        # ------------------------------------------------------
        # Panel de información
        # ------------------------------------------------------

        info_text.set_text(

            f"Tiempo : {t[frame]:6.2f} s\n\n"

            f"x      : {xi:7.3f} m\n"

            f"y      : {yi:7.3f} m\n"

            f"vx     : {vx[frame]:7.3f} m/s\n"

            f"v      : {v[frame]:7.3f} m/s\n"

            f"N      : {N[frame]:7.3f} N"

         )

        return (

            particle,

            weight_arrow,

            velocity_arrow,

            tangent_arrow,

            normal_arrow,

            info_text

        )

    # ==========================================================
    # Crear la animación
    # ==========================================================

    animation = FuncAnimation(
        fig,
        update,
        frames=len(t),
        interval=20,
        blit=False
    )

    # ==========================================================
    # Guardar GIF
    # ==========================================================

    print("\nGenerando animación...")

    animation.save(
        filename,
        writer="pillow",
        fps=30
    )

    plt.close(fig)

    print("\n========================================")
    print(" Animación generada correctamente")
    print("========================================")
    print(f"Archivo : {filename}")
    print(f"Frames  : {len(t)}")
    print("========================================\n")