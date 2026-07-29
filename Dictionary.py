my_dict={1:"Blue",2:"Green",3:"red",4:"Yellow",5:"Pink"}
print(my_dict)
dict={"name":"Mehedi","marks":[90,45,23,45,67],"age":30}
print(dict)

Dict={}
print("Empty Dictionary")
print(Dict)


Dict[0]="Blue"
Dict[1]="Mehedi"
# Dict[0]={1:"Blue"}
# Dict[1]={"Name":"Mehedi"}
print(Dict) 

Dict['Value_set'] = 2, 3, 4
print("\nDictionary after adding 3 elements: ")
print(Dict)

Dict["Name"]="Mehedi"
print(Dict)

#Nested Dictionary
Nested_dict={"Name":"mehedi","Marks":{"Math":90,"English":85,"Science":80}}
print(Nested_dict)

#Accesing a value from a  dictionary
print(Nested_dict["Marks"]["Math"])
dict2={"Name":"Mehedi","Marks":90,"Age":30}
print(dict2["Name"])
#Accesing a value from a nested dictionary
print(Nested_dict["Marks"]["Math"])

#copying a dictionary
dict3=dict2.copy()
print(dict3)
#clear a dictionary
dict2.clear()
print(dict2)

print(dict3)
#accessing a value from the copied dictionary by using get() method
print(dict3.get("Name"))

#printing all the items in the dictionary
print(dict3.items())
#printing all the keys in the dictionary
print(dict3.keys())
#printing all the values in the dictionary
print(dict3.values())

#pop an item from the dictionary
print(dict3.pop("Marks"))
print(dict3)

#removes the last inserted key-value pair from a dictionary.
dict3.popitem()
print(dict3)

print(dict3)

#update a dictionary
dict3.update({4:"Yellow",5:"Pink"})
print(dict3)

#number of entries in a dictionary
print(len(dict3))
#printing the keys as a list
print(list(dict3.keys()))