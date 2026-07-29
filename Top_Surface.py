import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Create figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Parameters
u = np.linspace(0, np.pi, 100)
v = np.linspace(0, 2*np.pi, 100)

u, v = np.meshgrid(u, v)

# Parametric heart surface equations
x = 16 * np.sin(u)**3 * np.cos(v)
y = 16 * np.sin(u)**3 * np.sin(v)
z = (13 * np.cos(u) - 5 * np.cos(2*u) - 2 * np.cos(3*u) - np.cos(4*u))

# Plot surface
ax.plot_surface(x, y, z, cmap='Reds', edgecolor='none')

# Labels
ax.set_title("3D Heart Surface")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()