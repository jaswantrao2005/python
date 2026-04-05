#4
class Parent:
    def assign_name(self,name):
        self.name=name
    def show_name(self):
        return self.name
    
class Child(Parent):
    def assign_age(self,age):
        self.age=age
    def show_age(self):
        return self.age
    
class Grandchild(Child):
    def assign_gender(self,gender):
        self.gender=gender
    def show_gender(self):
        return self.gender
    
gc=Grandchild()

gc.assign_name("arthx")
print(gc.show_name())
print("-------------")
gc.assign_age(12)
gc.assign_gender("m")

print(gc.show_age())
print(gc.show_gender())

    