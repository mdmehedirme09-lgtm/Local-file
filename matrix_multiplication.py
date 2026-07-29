matrix1=[[1,2,3,4],
         [5,6,7,8]]
matrix2=[[1,2],
         [3,4],
         [6,7],
         [8,0]]


result=[[0,0],
        [0,0]]

for i in range(len(matrix1)):#i iterates through rows of matrix1
    for j in range(len(matrix2[0])):
        for k in range(len(matrix1[0])):
            result[i][j]+=matrix1[i][k]*matrix2[k][j]
           #
           # print(*result) print(result)
print(result)
for row in result:
    print(*row)
