#Dictionary
Fru={"Mango":10,"apple":25,"litchi":80,"strawberry":50}
print(Fru)
print(type(Fru))
#extracting keys and values
print(Fru.keys())
print(Fru.values())

print("----------------------")
#modify a dictionary 
Fru["orange"]=1845
print(Fru)


Fru["apple"]=20
print(Fru)

print("========")

fru1={"kiwi":23,"pineapple":34}
fru2={"watermelon":45,"muskmelon":56,}
fru1.update(fru2)
print(fru1)


Fru.pop("Mango")
print(Fru)