# try and except 

#1

a=input("enter the number1:")
b=input("enter the number2:")

try:
    c=int(a)+b                         # bcoz 'b' is in string type and 'a' is in int type . so its goes to the exception . 
    print(c)

except  :
    print("error in try block ")    #when error will come . it goes to exception block .



# correct way is. in case of 'except' write  'except exception as e'