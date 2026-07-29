import numpy as np
import matplotlib.pyplot as plt

def function(x):
    return x*x*x

x=np.linspace(-10,10,400) 
y=function(x)
plt.figure(figsize=(6,20))
plt.plot(x,y,color="purple",linewidth=3)

plt.axhline(0,color="black",linewidth=1)
plt.axvline(0,color="black",linewidth=1)

plt.grid(True,linestyle="--",color="gray",linewidth=1,alpha=0.5)
plt.title("Quadratic function")
plt.xlabel("X-value")
plt.ylabel("Y-data")

plt.show()