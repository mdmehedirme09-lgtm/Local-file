
import matplotlib.pyplot as plt

x=[1,5,10,15,20]
y=[5,20,14,32,22]


plt.plot(x,y)
plt.scatter(x,y,marker='x',c='r')
plt.xlabel('temperature')
plt.ylabel('Resistance')
plt.show()