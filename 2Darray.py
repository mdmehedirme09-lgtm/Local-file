matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]]
# rows=3
# cols=3
# matrix=[]

# for i in range(rows):
#     row=[]
#     for j in range(cols):
#         val=int(input("Enter the value"))
#         row.append(val)
#     matrix.append(row)


#accesing elements
print(matrix[0][0])
print(matrix)
# Assuming your matrix is already populated
for row in matrix:
    print(row)
for row in matrix:
    print(*row) # The asterisk unpacks the list into individual arguments

#transposing a matrix
transpose=[]
for i in range(len(matrix[0])):
    new_row=[]
    for j in range(len(matrix)):
        new_row.append(matrix[j][i])
    transpose.append(new_row)
print(transpose)
for row in transpose:
    print(*row)

#matrix multiplication
matrix1=[[9,8,7],[3,5,6],[6,7,8]]
matrix2=[[1,2,3],[4,5,6],[7,8,9]]

result=[]
for i in range(len(matrix1)):
    new_row=[]
    for j in range(len(matrix2[0])):
        total=0
        for k in range(len(matrix1[0])):
            total += matrix1[i][k] * matrix2[k][j]
        new_row.append(total)
    result.append(new_row)
print(result)
for row in result:
    print(*row)

#inverse of a matrix
matrix3=[[1,0,0],
         [0,1,0],
         [0,0,1]]
print(matrix3)

