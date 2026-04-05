#inherritance 

class Vechile:                                                        #create parent class 
    def __init__(self,milage,cost):
        self.milage=milage
        self.cost=cost

    def show_vechile(self):
        print("i am a vechile ")
        print("vechile milage",self.milage)
        print("vechile cost",self.cost)

v1=Vechile(120,456789)                                     # intialize the object

print(v1.show_vechile())                                # invoking method through object

print("-------------")

class Car(Vechile):                                  #creating the child classs 
    def show_car(self):
        print("i am a car ")

c1=Car(300,567)                            #intiliazing the object for child class 
c1.show_vechile()                             # invoking parent class by the help of child class 
c1.show_car()                           # invoking the child class method 