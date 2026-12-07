import math

import matplotlib.pyplot as plt

plt.ion()


def simulate_trajectory(speed, angle, Cd):
    angle = math.radians(angle)

    vx = speed * math.cos(angle)
    vy = speed * math.sin(angle)

    x = 0.0
    y = 0.0

    x_values = [x]
    y_values = [y]

    # constant
    g = 9.81
    air_density = 1.225
    m = 0.43
    A = 0.038  # cross sectional area

    t = 0
    dt = 0.01

    while y >= 0:

        speed = math.sqrt(vx ** 2 + vy ** 2)

        Fd = 0.5 * air_density * Cd * A * speed ** 2

        Fdx = Fd * -(vx / speed)
        Fdy = Fd * -(vy / speed)

        ax = Fdx / m
        ay = Fdy / m - g

        x_new = x + vx * dt + 0.5 * ax * (dt ** 2)
        y_new = y + vy * dt + 0.5 * ay * (dt ** 2)

        # Using interpolation to make sure there is no negative y value
        if y_new < 0:
            fraction = y / (y - y_new)

            x = x + fraction * (x_new - x)
            y = 0
            t = t + fraction * dt

            x_values.append(x)
            y_values.append(y)

            break

        x = x_new
        y = y_new

        vx = vx + ax * dt
        vy = vy + ay * dt

        t = t + dt

        x_values.append(x)
        y_values.append(y)
        plt.clf()
        plt.plot(x_values, y_values, label='Quadratic drag', color='blue')
        plt.pause(0.01)
    return x_values, y_values, x, max(y_values), t


x_drag, y_drag, range_drag, height_drag, time_drag = simulate_trajectory(20, 60, 0.47)

print(f"Horizontal range: {range_drag:.2f} m")
print(f"Maximum height: {height_drag:.2f} m")
print(f"Flight time: {time_drag:.2f} s")

plt.xlabel("Horizontal distance (m)")
plt.ylabel("Height (m)")
plt.title("Football Trajectory with Air Resistance")

plt.grid(True)
plt.legend()
plt.ioff()
plt.show()