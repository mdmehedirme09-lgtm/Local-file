import numpy as np
import matplotlib.pyplot as plt

# Create grid
x = np.linspace(-1.5, 1.5, 200)
y = np.linspace(-1.5, 1.5, 200)
z = np.linspace(-1.5, 1.5, 200)

X, Y, Z = np.meshgrid(x, y, z)

# Heart surface equation (implicit)
F = (X**2 + (9/4)*Y**2 + Z**2 - 1)**3 - X**2 * Z**3 - (9/80)*Y**2 * Z**3

# Plot points close to surface
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Select surface points
mask = np.abs(F) < 0.01

ax.scatter(X[mask], Y[mask], Z[mask], s=1)

ax.set_title("3D Heart Shape")
plt.show()