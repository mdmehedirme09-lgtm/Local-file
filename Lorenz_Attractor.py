import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Parameters
sigma = 10
rho = 28
beta = 8 / 3

# Time settings
dt = 0.01
steps = 10000

# Arrays
x = np.zeros(steps)
y = np.zeros(steps)
z = np.zeros(steps)

# Initial condition
x[0], y[0], z[0] = 1, 1, 1

# Euler Method
for i in range(steps - 1):

    dx = sigma * (y[i] - x[i])
    dy = x[i] * (rho - z[i]) - y[i]
    dz = x[i] * y[i] - beta * z[i]

    x[i + 1] = x[i] + dx * dt
    y[i + 1] = y[i] + dy * dt
    z[i + 1] = z[i] + dz * dt

# Plot
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z, lw=0.5)

ax.set_title("Lorenz Attractor")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()