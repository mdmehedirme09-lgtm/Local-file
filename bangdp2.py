gdp_Bangladesh=[2551.02, 2716.49, 2482.85, 2248.85, 2129.8, 1965.24]
gdp_Ghana=[76.37, 74.26, 79.52, 70.04, 68.34, 67.30]



x=[2023, 2022, 2021, 2020, 2019, 2018]

import matplotlib.pyplot as plt

plt.plot(x, gdp_Bangladesh,marker='o',c='b',label="Bangladesh GDP")
plt.plot(x, gdp_Ghana,marker='o',c='g',label="Ghana GDP")
plt.xlabel('Year')
plt.ylabel('GDP(in Billion $)')
plt.title('Bangladesh&Ghana GDP comparison Over Years')


plt.grid(True)
plt.show()