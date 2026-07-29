import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Setup the figure and axis
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')
ax.grid(True, linestyle='--', alpha=0.6)
ax.set_title(r'$z(\theta) = 4e^{440i\theta} + 4e^{-170i\theta} + 1.3e^{-540i\theta}$')

# Lines for the "arms" and the path
line, = ax.plot([], [], 'o-', lw=2, color='royalblue', markersize=4) # The linkages
path_line, = ax.plot([], [], lw=1, color='crimson', alpha=0.8)       # The trace
dot, = ax.plot([], [], 'ro')                                         # The tip

# Data storage for the path
x_path, y_path = [], []

def z(theta):
    """Calculates the complex position and the individual vectors."""
    # Note: We multiply by theta to animate the rotation over time
    v1 = 4 * np.exp(1j * 440 * theta)
    v2 = 4 * np.exp(1j * -170 * theta)
    v3 = 1.3 * np.exp(1j * -540 * theta)
    return v1, v2, v3

def init():
    line.set_data([], [])
    path_line.set_data([], [])
    dot.set_data([], [])
    return line, path_line, dot

def update(frame):
    # theta ranges from 0 to 2*pi
    theta = frame
    v1, v2, v3 = z(theta)
    
    # Cumulative positions for the "arms"
    p0 = 0 + 0j
    p1 = v1
    p2 = v1 + v2
    p3 = v1 + v2 + v3
    
    # Update the linkages (0 -> p1 -> p2 -> p3)
    line.set_data([p0.real, p1.real, p2.real, p3.real], 
                  [p0.imag, p1.imag, p2.imag, p3.imag])
    
    # Update the trace path
    x_path.append(p3.real)
    y_path.append(p3.imag)
    path_line.set_data(x_path, y_path)
    
    # Update the moving tip
    dot.set_data([p3.real], [p3.imag])
    
    return line, path_line, dot

# Create animation
# We use a small step for theta because the frequencies (440, 170, 540) are very high
frames = np.linspace(0, 2 * np.pi, 2000)
ani = FuncAnimation(fig, update, frames=frames, init_func=init, 
                    blit=True, interval=10, repeat=False)

plt.show()