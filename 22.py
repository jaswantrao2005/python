#3 
# print value one by one .

from array import*

am=array( 'i',[2,4,5,6,7,78,89,8765])                    # i= for integer       u= for character       
print(len(am))

print("==========")

for j in range(8):            # we get length from len function 
    print(am[j])

print("==or==")

for e in am:
    print(e)

print("-------------------------")

newjas=array(am.typecode,(a for a in am ))              # these one will give integer of am , print one by one value of am 
for k in newjas:
    print(k)


print(";;;;;;;;;;;;;;;")
newkas=array(am.typecode,(a*a for a in am ))              # these one will give integer of am , print one by one value  and its square of am 
for k in newkas:
    print(k)