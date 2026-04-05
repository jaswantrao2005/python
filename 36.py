# numpy array mathmateics

# addition of numpy arrays 

import numpy as np
n1=np.array([10,20])
n2=np.array([30,40])

# addition of whole array 
print(np.sum([n1,n2]))

print("---------")
# addition of colum in the array 

print(np.sum([n1,n2],axis=0))

print("--------")
# addition ofrow in the array 

print(np.sum([n1,n2],axis=1))