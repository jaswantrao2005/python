# numpy intersection and differnce 

import numpy as np

n1=np.array([10,2,4,5,6,7])
n2=np.array([3,45,5,6,7,8])

# want common element betwwen two array 

print(np.intersect1d(n1,n2))
print("-----------")

# get unique element of n1 from n2 

print(np.setdiff1d(n1,n2))

print("---------")
#similarly of n2 from n1 

print(np.setdiff1d(n2,n1))