# joining numpy arrays 

import numpy as np                                # it comes on one by one 
n1=np.array([10,20,30])                   
n2=np.array([40,50,60])

print(np.vstack((n1,n2)))

print("-----------")

print(np.hstack((n1,n2)))                    # it come in one horizontal line 

print("----------")

print(np.column_stack((n1,n2)))              # it turns one row into one colums.