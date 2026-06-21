def euler_step(x, vx, ax, dt):

    vx_new = vx + ax * dt

    x_new = x + vx * dt

    return x_new, vx_new

def euler_cromer_step(x, vx, ax, dt):

    vx_new = vx + ax * dt

    x_new = x + vx_new * dt

    return x_new, vx_new

def rk4_step(
    x,
    vx,
    dt,
    acceleration_function,
    curve_prime,
    curve_second
):

    def f(x, vx):
        return acceleration_function(
            x,
            vx,
            curve_prime,
            curve_second
        )

    k1x = vx
    k1v = f(x, vx)

    k2x = vx + 0.5 * dt * k1v
    k2v = f(
        x + 0.5 * dt * k1x,
        vx + 0.5 * dt * k1v
    )

    k3x = vx + 0.5 * dt * k2v
    k3v = f(
        x + 0.5 * dt * k2x,
        vx + 0.5 * dt * k2v
    )

    k4x = vx + dt * k3v
    k4v = f(
        x + dt * k3x,
        vx + dt * k3v
    )

    x_new = x + dt * (
        k1x + 2*k2x + 2*k3x + k4x
    ) / 6.0

    vx_new = vx + dt * (
        k1v + 2*k2v + 2*k3v + k4v
    ) / 6.0

    return x_new, vx_new