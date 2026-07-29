import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

ax=plt.axes(projection="3d")

x=np.linspace(0,10,100)
y=np.linspace(0,10,100)

X,Y=np.meshgrid(x,y)

r=np.sqrt(X*X+Y*Y)
z=np.cos(r)

ax.plot_surface(X,Y,z,color="red",lw=2)

plt.show()