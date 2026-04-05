#5 
# taking user input 

from array import*

arr=array('i',[])

n=int(input("enter the length of the arrray "))

for i in range(n):
    x=int(input("enter the value of the array "))
    arr.append(x)

print(arr)

# find the index by giving one array value 

val=int(input("enter the value for search "))
k=0

for j  in arr:
    if j==val:
        print(k)
        break

    k=k+1

# find index value by index function

print(arr.index(val))

    

    
