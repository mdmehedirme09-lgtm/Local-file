class Animal:
    def eat(self):
        print("I can eat")
    def sleep(self):
        print('I can sleep')
class Dog(Animal):
    def bark(self):
        print("I can bark!")

Dog1=Dog()
Dog1.bark
