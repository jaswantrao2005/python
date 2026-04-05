#decision making and looping statement in python 

#decision making 

#if else 

a=10
b=20
c=int(input("enter the number "))
if (a>b) & (a>c):
    print("a is bigger")
elif(b>a) & (b>c):
    print("b is bigger ")
else:
    print(" c is biger")

print("-----------------")

#tuple with if 
tup=("a","b","c","d","fj")
na=input("enter alphabet ")

if na  in tup:
    print("it is inside tup")
else:
    print("it is not in tup")

print("-----------------")

#list with if 
l1=["a","b","d"]
if l1[0] == "a":
    l1[0]="z"
    print(l1)
else:
    l1[0]="q"
    print(l1)

# dictionary in python
d1={"k1":10,"k2":20,"k3":30}

if d1["k1"]==10:
   d1["k1"]= d1["k1"]+100
   print(d1)


