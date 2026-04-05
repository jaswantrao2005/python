#2

# over riding init method in child class 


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

class Car(Vechile):                                           #creating the child classs


    def __init__(self, milage, cost,tyers,hp):             # over rdding init method from parent class
        super().__init__(milage, cost)                          # super is used when we di override 
        self.tyers=tyers
        self.hp=hp


    def show_car(self):

        print("i am a car ")
        print("number of tyers ",self.tyers)
        print("the horse power is",self.hp)

c1=Car(300,567,1209,89)                            #intiliazing the object for child class       #milage, cost,tyers,hp
c1.show_vechile()                             # invoking parent class by the help of child class 
c1.show_car()                           # invoking the child class method 