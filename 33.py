#checking the shape of Numpy array 

import numpy as np
n1=np.array([[4,5,6],[9,7,8]])
print(n1.shape)
print("-------")

# we can change the shape also 
n1.shape = (3,2)
print(n1)
