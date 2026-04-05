# simple while loop 

i=1
while i<=10:
    print(i)
    i=i+1

print("--------------")
#multiplication table 

i=int(input("enter the number:"))
n=1
while n<=10:
    print( i,"*",n,"=",i*n)
    n=n+1
    

print("================")

l1=[1,2,3,4,345]
i=0
while i<len(l1):
    l1[i]=l1[i]+100
    i=i+1
    
print(l1)
