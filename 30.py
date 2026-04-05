#3 

# implemention using queue 
from queue import LifoQueue
stack=LifoQueue(maxsize=3)         # maxsize is optional
stack.put("qx")
stack.put(2)
stack.put(5)
print(stack.qsize())

print(stack.full())
print(stack.get())
print(stack.full())
print("-----------")
print(stack)