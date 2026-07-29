import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

ax=plt.axes(projection="3d")

theta=np.linspace(0,np.pi,100)
phi=np.linspace(0,2*np.pi,100)

theta,phi=np.meshgrid(theta,phi)

x=np.sin(theta)*np.cos(phi)
y=np.sin(theta)*np.sin(phi)
z=np.cos(theta)

ax.plot_surface(x,y,z,color="green")

plt.show()