list=['marker','pen','book','eraser',"notebook",'pen','pencil','pen']

print(list)
print(list[0])
print(list[-1])
#print the list in reverse order
print(list[::-1])
#print the list from index 1 to 3
print(list[0:3])
#print the last 3 element
print(list[-3:])
#print the list by step 2
print(list[0:5:2])
#add an element at the end of the lidt
list.append('pencil')
print(list)
list.append('notebook')
print(list)
#count the number of element in the list
print(len(list))
#count the number of times 'pen' appears in the list
print(list.count('pen'))

#modify an element in the list
list[0]="modify_This_value"
print(list)


#some list operations
l=[1,2,3,4,5]
#printing the first 4 element of the list
print(l[:4])
#printing the list from index 3 to the end
print(l[3:])

list=[3,4,6,1,2]
# start from index 1
# stop before index 2
list[1:2]=[7,8]
print(list)

list2=[1,2,3,4]*3
print(list2)
list3=[]
print(list3)