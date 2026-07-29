import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

ax=plt.axes(projection="3d")

x=np.linspace(-10,20,100)
y=np.linspace(-10,20,100)
X,Y=np.meshgrid(x,y)
z=2-X-Y

ax.plot_surface(X,Y,z,color="red",lw=2)

plt.show()