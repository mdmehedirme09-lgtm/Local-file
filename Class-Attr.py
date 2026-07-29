class Student():
    def __init__(self,fullname):
        self.name=fullname
        print("Adding new student in Database")
        
Student1=Student("Rahat")  
print(Student1)
print(Student1.name)   

Student2=Student('Maliha')
print(Student2.name)