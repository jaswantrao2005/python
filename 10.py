#create a class with constructor                                                  """
"""
A constructor is a special method in a class that automatically runs when you create an object.

👉 It is used to set initial values (like a setup) for the object.

🧱 Think of it like this:
Imagine you're building a new robot 🦾.
The constructor is the blueprint setup that says:

“Whenever I make a new robot, give it two arms and one battery.”
"""
# constructor name with the help of init method 
#2

class employee:
    def __init__(self,name,age,salary,gender):
         self.name=name
         self.age=age
         self.salary=salary
         self.gender=gender 

    def show_employee_details(self):
         print("name of the employee",self.name)
         print("name of the age",self.age)
         print("name of the salary",self.salary)
         print("name of the gender",self.gender)
        
e1=employee("jas",20,456789000000,"m")

print(e1.show_employee_details())

