#list 
L1=[1,"a",True,"dkmof",203,"foigj",3]
print(L1)
print(type( L1))
print(L1[1])
print(L1[2:5])
print(L1[-1])

print("---------------------------")
L1[0]=100
print(L1)
L1.append("dfl")
print([L1])
L1.pop()
print(L1)
L1.reverse()
print(L1)
L1.insert(2,"false")
print(L1)

print("------------------")
L2=["mango","orange","apple"]
L2.sort()
print(L2)

print("============")
L3=[1,2,3]
L4=[4,"a",True]
print(L3+L4)
print(L3*3)