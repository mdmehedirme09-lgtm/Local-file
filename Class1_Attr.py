class Student():
    def __init__(self,fullname,Marks):
        self.name=fullname
        self.marks=Marks
        print("Adding new student in Database")
        
Student1=Student("Rahat",90) 
print(Student1)
print(Student1.name)
print(Student1.marks)   

Student2=Student('Maliha',98)
print(Student2.name)
print(Student2.marks)   