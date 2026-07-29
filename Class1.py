class Dog:
    #Class Attribute
    attr1="mammal" 
    #instance attribute
    def __init__(self,name):
        self.name=name
    


Rodger=Dog("Rodger")
Tommy=Dog("Tommy")

print(f"{Rodger.name} is a {Rodger.attr1}")
print(f"{Tommy.name} is a {Tommy.attr1}")   