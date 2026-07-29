class Car():
    def __init__(self,brand,size,color):
        self.brand=brand
        self.size=size
        self.color=color
        print("This is the new car information")
    def range(self):
        print("this describes the car range:")    


Car1=Car("Marcedes",20,"Blue")
Car2=Car("BMW",50,"Red")

print(Car1.brand,Car1.size,Car1.color,Car1.range)
print(Car2.brand,Car2.size,Car2.color,Car2.range)

