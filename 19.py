# final keyword

#3

a=int(input("enter the number 1:"))
b=int(input("enter the number 2:"))

try:
    if a>b:
        print(f"{a} is greater than {b}")
    else:
        print(f"{b} is greater than {a}")

except Exception as e:
    print(e)

finally:
    print("finally keyword is used")