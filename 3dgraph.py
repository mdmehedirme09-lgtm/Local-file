import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

ax=plt.axes(projection="3d")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel("Z-axis",color="Red",fontsize=10)    
ax.scatter(3,5,7,color='blue',marker="x",linewidth=2)
ax.scatter(4,5,6,color="red",marker="x",linewidth=2)
plt.show()