#numpy
import numpy as np
n1=np.array([1,2,34])
print(n1)

print(type(n1)) 

n2=np.array([[4,5,6],[9,7,8]])
print(n2)

print("======")

n3=np.zeros((2,2))               # intializing with zeros 
print(n3)

print("-------")

n4=np.zeros((3,5)) 
print(n4)

print("---------")

n5=np.full((2,3),9)          # intializing with same number 
print(n5)

print(" -----")               # intializing numpy array within a range 

n6=np.arange(10,18)                # last one will not take part 
print(n6)
print("-=+---=--=---")
n7=np.arange(1,20,4)            # arrange with gaping of 4
print(n7)

print(";;------;;")      # intialiszing numpy array with random value

n8=np.random.randint(1,100,5)    # give 5 random value of range 1 to 100
print(n8)