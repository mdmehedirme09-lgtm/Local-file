#size of row and column of matrix
row=int(input("Enter the number of rows: "))
column=int(input("Enter the number of columns: "))

# matrix=[[1,2,3],
#         [4,5,6],
#         [7,8,9]]

matrix=[]
for i in range(row):
    row=[]
    for j in range(column):
        val=int(input("Enter the value: "))
        row.append(val)
    matrix.append(row)
print(matrix)
#printing the matrix more precisely
for row in matrix:
    print(*row)
#determinant of any size of matrix
def determinant(matrix):
    if(len(matrix)==1):
        return matrix[0][0]
    if(len(matrix)==2):
        return matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
    det=0
    for i in range(len(matrix)):
        sub_matrix=[]
        for j in range(1,len(matrix)):
            row=[]
            for k in range(len(matrix)):
                if(k!=i):
                    row.append(matrix[j][k])
            sub_matrix.append(row)
        det=det+matrix[0][i]*determinant(sub_matrix)*(-1)**i

    return det

print("Determinant of the matrix is:",determinant(matrix))