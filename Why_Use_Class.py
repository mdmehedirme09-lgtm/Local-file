"""
Why Use Class?
Suppose we want to implplement a program that store 15 syudent information 
like name, age, roll number, class, section, etc. 
We can do this by using 15 different variables but it is not a good practice. 
It will be difficult to manage and maintain the code.
in this case we can use class to store the information of 
each student in a structured way.
"""


#in normal coding style
# Student 1
name1 = "Rahim"
age1 = 20
roll1 = 101
class1 = "CSE"
favorite_color1 = "Blue"
height1 = 5.6
group1 = "A"

# Student 2
name2 = "Karim"
age2 = 21
roll2 = 102
class2 = "EEE"
favorite_color2 = "Red"
height2 = 5.7
group2 = "B"

# Student 3
name3 = "Sakib"
age3 = 22
roll3 = 103
class3 = "ME"
favorite_color3 = "Green"
height3 = 5.8
group3 = "A"

# Student 4
name4 = "Nayeem"
age4 = 20
roll4 = 104
class4 = "CSE"
favorite_color4 = "Black"
height4 = 5.5
group4 = "C"

# Student 5
name5 = "Jamil"
age5 = 23
roll5 = 105
class5 = "CE"
favorite_color5 = "White"
height5 = 5.9
group5 = "B"

# Student 6
name6 = "Hasan"
age6 = 21
roll6 = 106
class6 = "EEE"
favorite_color6 = "Blue"
height6 = 5.4
group6 = "A"

# Student 7
name7 = "Rafi"
age7 = 22
roll7 = 107
class7 = "CSE"
favorite_color7 = "Yellow"
height7 = 5.8
group7 = "C"

# Student 8
name8 = "Mim"
age8 = 20
roll8 = 108
class8 = "BBA"
favorite_color8 = "Pink"
height8 = 5.3
group8 = "B"

# Student 9
name9 = "Tania"
age9 = 21
roll9 = 109
class9 = "English"
favorite_color9 = "Purple"
height9 = 5.4
group9 = "A"

# Student 10
name10 = "Rupa"
age10 = 22
roll10 = 110
class10 = "Math"
favorite_color10 = "Orange"
height10 = 5.5
group10 = "C"

# Student 11
name11 = "Arif"
age11 = 20
roll11 = 111
class11 = "Physics"
favorite_color11 = "Gray"
height11 = 5.6
group11 = "B"

# Student 12
name12 = "Nabila"
age12 = 23
roll12 = 112
class12 = "Chemistry"
favorite_color12 = "Blue"
height12 = 5.2
group12 = "A"

# Student 13
name13 = "Shuvo"
age13 = 21
roll13 = 113
class13 = "CSE"
favorite_color13 = "Red"
height13 = 5.9
group13 = "C"

# Student 14
name14 = "Lima"
age14 = 22
roll14 = 114
class14 = "EEE"
favorite_color14 = "Green"
height14 = 5.4
group14 = "B"

# Student 15
name15 = "Rasel"
age15 = 20
roll15 = 115
class15 = "ME"
favorite_color15 = "Black"
height15 = 5.7
group15 = "A"

for i in range(15):
    print(f"Name{i+1}", globals()[f'name{i+1}'])
    print(f"Age{i+1}:",globals()[f'age{i+1}'])
    print(f"Roll{i+1}:",globals()[f'roll{i+1}'])
    print(f"Class{i+1}:",globals()[f'class{i+1}'])
    print(f"Favorite Color{i+1}:",globals()[f'favorite_color{i+1}'])
    print(f"Height{i+1}:",globals()[f'height{i+1}'])
    print(f"Group{i+1}:",globals()[f'group{i+1}'])

#Lokk this task is very difficult to manage and maintain.
#Now we will use class to store the information of each student
#  in a structured way.

#Using class
class Student:
    def __init__(self,name,age,roll,class_name,favorite_color,height,group):
        self.name=name
        self.age=age
        self.roll=roll
        self.class_name=class_name
        self.favorite_color=favorite_color
        self.height=height
        self.group=group
    def show_info(self):
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"Roll:{self.roll}")
        print(f"Class:{self.class_name}")
        print(f"Favorite Color:{self.favorite_color}")
        print(f"Height:{self.height}")
        print(f"Group:{self.group}")

Student1=Student("Rahim",20,101,"CSE","Blue",5.6,"A")
Student2=Student("Karim",21,102,"EEE","Red",5.7,"B")
Student3=Student("Sakib",22,103,"ME","Green",5.8,"A")
Student4=Student("Nayeem",20,104,"CSE","Black",5.5,"C")
Student5=Student("Jamil",23,105,"CE","White",5.9,"B")
Student6=Student("Hasan",21,106,"EEE","Blue",5.4,"A")
Student7=Student("Rafi",22,107,"CSE","Yellow",5.8,"C")
Student8=Student("Mim",20,108,"BBA","Pink",5.3,"B")
Student9=Student("Tania",21,109,"English","Purple",5.4,"A")
Student10=Student("Rupa",22,110,"Math","Orange",5.5,"C")
Student11=Student("Arif",20,111,"Physics","Gray",5.6,"B")
Student12=Student("Nabila",23,112,"Chemistry","Blue",5.2,"A")
Student13=Student("Shuvo",21,113,"CSE","Red",5.9,"C")
Student14=Student("Lima",22,114,"EEE","Green",5.4,"B")
Student15=Student("Rasel",20,115,"ME","Black",5.7,"A")


for i in range(15):
    student=globals()[f'Student{i+1}']
    student.show_info()

"""So,this is more structured and easy to manage and maintain. 
 We can easily access the information of each student by using
  the class attributes and methods."""


#we can also use a list to stire the information of each Student

class Student:

    def __init__(self, name, age, roll, student_class,
                 favorite_color, height, group):

        self.name = name
        self.age = age
        self.roll = roll
        self.student_class = student_class
        self.favorite_color = favorite_color
        self.height = height
        self.group = group

    def show_info(self):

        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll:", self.roll)
        print("Class:", self.student_class)
        print("Favorite Color:", self.favorite_color)
        print("Height:", self.height)
        print("Group:", self.group)
        print("------------------------")


# Store all students in a list
students = [

    Student("Rahim", 20, 101, "CSE", "Blue", 5.6, "A"),
    Student("Karim", 21, 102, "EEE", "Red", 5.7, "B"),
    Student("Sakib", 22, 103, "ME", "Green", 5.8, "A"),
    Student("Nayeem", 20, 104, "CSE", "Black", 5.5, "C"),
    Student("Jamil", 23, 105, "CE", "White", 5.9, "B"),
    Student("Hasan", 21, 106, "EEE", "Blue", 5.4, "A"),
    Student("Rafi", 22, 107, "CSE", "Yellow", 5.8, "C"),
    Student("Mim", 20, 108, "BBA", "Pink", 5.3, "B"),
    Student("Tania", 21, 109, "English", "Purple", 5.4, "A"),
    Student("Rupa", 22, 110, "Math", "Orange", 5.5, "C"),
    Student("Arif", 20, 111, "Physics", "Gray", 5.6, "B"),
    Student("Nabila", 23, 112, "Chemistry", "Blue", 5.2, "A"),
    Student("Shuvo", 21, 113, "CSE", "Red", 5.9, "C"),
    Student("Lima", 22, 114, "EEE", "Green", 5.4, "B"),
    Student("Rasel", 20, 115, "ME", "Black", 5.7, "A")

]


# Print all students information
for student in students:
    student.show_info()