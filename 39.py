#numpy matrix 

# this is the 3*3 matrix 
import numpy as np
n1=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(n1)

print("---------")
#for getting row 
print(n1[0])
print(n1[2])

print("---------")
# for getting colum

print(n1[:,0])
print(n1[:,1])

print("-----")
# transpose the numpy matrix 
print(n1.transpose())

print("-=----=--=---=---=-")

# doing matrix multiplication 
n2=np.array([[9,8,7],[6,5,4],[3,2,1]])
print(n2)

print("=========")

print(n1.dot(n2))             #n1*n2

print("==========")

print(n2.dot(n1))               #n2*n1