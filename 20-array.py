#1D- array 
# array implementation - question written in notes 
#1 
print("how many element inside the array " ,end="")
num=input()
arr=[]
print("\n enter",num,"Element",end="")
num=int(num)
for i in range (num):
    element=input()
    arr.append(element)

print("\n the array element are ")
for i in range (num):
    print(arr[i],end=",")
