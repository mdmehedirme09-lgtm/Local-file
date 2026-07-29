class Dog:
    #class attribut
    attr="mammal"
    def __init__(self,name):
        self.name=name
        #print(self.name)
    def speak(self):
        print("My name is {}".format(self.name))    



Tommy=Dog("Tommy")        
Tommy.speak()
Rodger=Dog("rodger")
Rodger.speak()