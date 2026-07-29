import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

ax=plt.axes(projection="3d")

t=np.linspace(0,10*np.pi,100)

z=t
y=np.cos(t)
x=np.sin(t)

ax.plot(x,y,z,c='red',lw=2)

plt.show()