# try ,except ,else

#2.1

a=int(input("enter the number "))


try:
    if a%2==0:
        print(f"{a}is an even number ")
    else:
        print(f"{a} is an odd number ")

except Exception as e:
    print (e)

else:
    print("else clause will get executed ")           # when try block will execute then else block will execute.
