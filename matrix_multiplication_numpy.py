import numpy as np

A = np.array([
    [1, 2,3],
    [3, 4,4],
     [2,3,4]
])

B = np.array([
    [5, 6,5],
    [7, 8,6],
     [2,3,5]
])

C = np.dot(A, B)

print(C)