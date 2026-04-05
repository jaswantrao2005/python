#set   = in set no duplicacy 
 
s={1,3,5,1,4,5,5,"a","b"}                                       #true==1 , false==0  false=false 
print(s)

#set operation 
s1={1,"a",True,2,False}
s1.add("hello")
print(s1)
s1.update([10,20,30])
print(s1)
s1.remove("a")
print(s1)  

print("-----------------")
#set function 
s3={1,2,3,4,5,5}
s4={4,5,6,7}
print(s3.union(s4))
print(s3.intersection(s4))
