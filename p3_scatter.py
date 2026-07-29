import pandas as pd
import matplotlib.pyplot as plt

x=[5,7,8,7,2,17,2,9,4,11,12,9,6,4,9,6,4,8,10,12,14,16,18,20]
y=[99,86,87,88,100,86,103,87,94,78,77,85,86,78,94,88,91,87,100,86,85,82,35,94]

plt.style.use('fivethirtyeight')

plt.scatter(x,y,s=50,c='red',marker='o',edgecolors='blue',linewidths=1,alpha=0.75)
plt.show()