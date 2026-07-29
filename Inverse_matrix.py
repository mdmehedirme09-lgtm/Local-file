matrix=[[10,2,3,4],[4,5,6,7],[7,8,9,10],[11,12,13,14]]
#inverse of a matrix
def inverse(matrix):
    inverse_matrix=[]
    for i in range(len(matrix)):
        new_row=[]
        for j in range(len(matrix[0])):
            if(i==j):
                new_row.append(1)
            else:
                new_row.append(0)
        inverse_matrix.append(new_row)
    return inverse_matrix
print(inverse(matrix))