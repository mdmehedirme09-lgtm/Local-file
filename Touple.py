touple=(12,3,4,"marker")
print(touple)

#add an element in touple
touple=touple+("pen",)
print(touple)
#count the number of element in touple
print(len(touple))
#count the number of times 'pen' appears in the touple  
print(touple.count("pen"))
print(touple.count("eraser"))

print(touple[0])
print(touple[-1])

print(touple[0:3])
print(touple[::-1])
print(touple[-3:])
print(touple[0:5:2])