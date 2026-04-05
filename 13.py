#3 

# multiple inherritance 

class Parent1():
    def assign_str_one(self, str1):
        self.str1 = str1

    def show_str_one(self):
        return self.str1
    

class Parent2():
    def assign_str_two(self, str2):
        self.str2 = str2

    def show_str_two(self):
        return self.str2
    

class Child(Parent1, Parent2):
    def assign_str_three(self, str3):
        self.str3 = str3

    def show_str_three(self):
        return self.str3


# Creating object of Child class
c1 = Child()

# Assign values using parent and child methods
c1.assign_str_one("one")
c1.assign_str_two("two")
c1.assign_str_three("three")

# Display values
print(c1.show_str_one())    # Output: one
print(c1.show_str_two())    # Output: two
print(c1.show_str_three())  # Output: three
