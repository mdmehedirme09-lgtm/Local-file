import numpy as np
#Define two matrix

mat1=np.array([[1,2,3,4],
               [5,6,7,8],
               [4,5,6,7]])

mat2=np.array([[1,2,3],
               [4,5,6],
               [7,8,9],
               [1,2,3]])

result=np.dot(mat1,mat2)
print(result)