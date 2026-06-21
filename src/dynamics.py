g = 9.81


def acceleration_x(
    x,
    vx,
    curve_prime,
    curve_second
):

    if abs(x + 1.5) < 1e-6:
        print("ACCELERATION FUNCTION UPDATED")



    """
    Ecuación de movimiento para una curva y(x) arbitraria.
    """

    yp = curve_prime(x)
    ypp = curve_second(x)

    ax = -((g + ypp * vx**2) * yp) / (1 + yp**2)

    return ax


def acceleration_y(
    x,
    vx,
    curve_prime,
    curve_second
):

    yp = curve_prime(x)
    ypp = curve_second(x)

    ax = acceleration_x(
        x,
        vx,
        curve_prime,
        curve_second
    )

    ay = ypp * vx**2 + yp * ax

    return ay