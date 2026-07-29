import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

ax=plt.axes(projection="3d")

ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel("Z-axis")

#color the axis line

ax.xaxis.line.set(c="red",lw=2)
ax.yaxis.line.set(c="blue",lw=2)
ax.zaxis.line.set(c="green",lw=2)


ax.xaxis.pane.set_facecolor("lightgreen")
ax.yaxis.pane.set_facecolor("lightblue")
ax.zaxis.pane.set_facecolor("lightyellow")

ax.scatter(0,0,0,c="black",lw=2,marker='o',label="origin(0,0,0)")
ax.scatter(3,5,7,color="blue",marker="x",linewidth=2)
ax.scatter(4,5,6,color="red",marker="x",linewidth=2)

ax.grid(False)
plt.show()
