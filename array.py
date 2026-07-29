#declare an array
number=[3,4,5,6,7,8,9,10]
#take input from user

'''
number=[]
for i in range(5):
    num=int(input("Enter a number:"))
    number.append(num)
print(number)
'''
print(number[0])


#add an element to the end of the array
number.append(100)
print(number)

#add an element at a specific index
number.insert(2,200)
print(number)

#remove an element from the array
number.remove(5)
print(number)
#remove an element at a specific index
number.pop(3)
print(number)

#shape of an array
print(len(number))

#sorting an array
number.sort()
print(number)

#multiply each element by 2
for i in range(len(number)):
    number[i]=number[i]*2
print(number)    

#adding 5 to each element
for i in range(len(number)):
    number[i]=number[i]+5
print(number)

#dividing each element by 2
for i in range(len(number)):
    number[i]=number[i]/2
print(number)

number2=[1,2,3,4,5,6,7,8]

#adding two arrays element-wise
#method 1
result=[]
for i in range(len(number)):
    result.append(number[i]+number2[i])
print(result)

#method 2
result2=[0]*len(number)
for i in range(len(number)):
    result2[i]=number[i]+number2[i]
print(result2)

#multiplying two arrays element-wise
result3=[]

for i in range(len(number)):
    result3.append(number[i]*number2[i])
print(result3)

result4=[0]*len(number)
for i in range(len(number)):
    result4[i]=number[i]*number2[i]
print(result4)
    
#dividing two arrays element-wise
result5=[]
for i in range(len(number)):
    result5.append(number[i]/number2[i])
print(result5)

#convert element to nearest integer
result6=[]

for i in range(len(result5)):
    result6.append(round(result5[i]))
print(result6)

#floor division of two arrays element-wise
result7=[]
for i in range(len(number)):
    result7.append(number[i]//number2[i])
print(result7)

#ceilling division of two arrays element-wise
result8=[]
for i in range(len(number)):
    result8.append(-(-number[i]//number2[i]))
print(result8)

import math

print([math.ceil(x) for x in result5])
print([math.floor(x) for x in result5])
