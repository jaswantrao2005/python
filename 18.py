# try ,except ,else

#2.2

a=int(input("enter the number "))


try:
    if a%2==0:
        print(f"{b}is an even number ")
    else:
        print(f"{b} is an odd number ")

except Exception as e:
    print (e)                           # it tells the reason what is exception .

else:
    print("else clause will get executed ")           # when try block will execute then else block will execute.
