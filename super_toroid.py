import numpy as np
import matplotlib.pyplot as plt

# Parameters (IMPORTANT for shape)
R = 2.5     # major radius
r = 1.2     # tube radius
n1 = 0.5    # vertical shaping
n2 = 3.0    # horizontal shaping (THIS makes it "super")

# Grid
u = np.linspace(-np.pi, np.pi, 200)
v = np.linspace(-np.pi, np.pi, 200)
u, v = np.meshgrid(u, v)

# Super functions
def s_cos(x, n):
    return np.sign(np.cos(x)) * (np.abs(np.cos(x)) ** n)

def s_sin(x, n):
    return np.sign(np.sin(x)) * (np.abs(np.sin(x)) ** n)

# Supertoroid equations (THIS is the real one)
x = (R + r * s_cos(v, n1)) * s_cos(u, n2)
y = (R + r * s_cos(v, n1)) * s_sin(u, n2)
z = r * s_sin(v, n1)

# Plot
fig = plt.figure(figsize=(8,8))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(x, y, z, cmap='plasma', edgecolor='none')

ax.set_box_aspect([1,1,1])
ax.set_title("Super Toroid (Facebook-style shape)")

plt.show()