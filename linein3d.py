import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

ax=plt.axes(projection="3d")

#set the axis label
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel('Z-axis')

#set the axis line
ax.xaxis.line.set(c="red",lw=2)
ax.yaxis.line.set(c="blue",lw=2)
ax.zaxis.line.set(c="green",lw=2)

#set the axis plane color
ax.xaxis.pane.set_facecolor("lightgreen")
ax.yaxis.pane.set_facecolor("orange")
ax.zaxis.pane.set_facecolor('lightblue')

#ine x=t,y=2t,z=3t
t=np.linspace(0,10,100)
x=t
y=2*t
z=3*t

ax.plot(x,y,z,c="royalblue",lw=2)

plt.show()