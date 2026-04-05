#7
#user input and delete array 

tot=int(input("enter the size "))
arr=[]
for i in range(tot):
    x=int(input("rnter the number "))
    arr.append(x)

print(arr)
val=int(input("enter the delted value "))

if val in arr:
    arr.remove(val)

    print("the new array ")
    for j in range(tot-1):
        print(arr)

else: 
    print("the element doesnot exit in array")




# we can directly use delete in array to remove an element