
#2 

from array import*

val=array('i',[1,4,5,6,7,73,-56])
print(val)

print(val.buffer_info())            # it tells the array address and size

print("==========")

val.reverse()
print(val)
