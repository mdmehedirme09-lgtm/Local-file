L1 = [10, 20, 30, 25, 32, 45, 50]
#sum() function returns the sum of all the elements in a list
s1=sum(L1)
print(s1)
#sum of the all elements in the list L2
L2 = [80, 70, 78, 55, 62]
s2=sum(L2)
print(s2)

print(s1-s2)


a=98.23564657632
#round() function rounds a number to a specified number of decimal places
print(round(a,3))
print(round(a,2))

print(round(-7.8999))
#abs() function returns the absolute value of a number
print(abs(-7.8999))

#maximum value in a list
print(max(L1))
print(max(L2))

#minimum value in a list
print(min(L1))
print(min(L2))
#min()compares the ascii value of a character
# 'A' = 65
# 'B' = 66
# 'a' = 97
# 't' = 116
sampleObj = ['B','a','t','A']
print(min(sampleObj))
#using sorted() function to sort a listr
sampleObj = (3,6,8,2,5,8,10)
#Descending order
print(sorted(sampleObj,reverse=True))
#Ascending order
print(sorted(L1))
#sorting a dictionary keys
sampledict = {'a':'sss','g':'wq','t':2}
print(sorted(sampledict,key= len))


num = [2.5, 3, 4, -5]
numSum = sum(num)
print(numSum)
#sum(num,20)=sum(num)+20
numSum = sum(num, 20)
print(numSum)