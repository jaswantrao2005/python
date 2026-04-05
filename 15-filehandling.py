#1

#open mode

#f=open("text1.txt" )                      #f=file pointer(we can write anything in case of 'f')

#read='r'
#write='w'

f=open("text1.txt","r")
content=f.read()                               
print(content)    

print("---------------")


f=open("text2.txt","w")
f.write("i am learning file handling ")
f.close()

#append -'a'
f=open("text3.txt","a")
add_write=f.write("i am a robbish bor \n but i am good ")
print(add_write)

print("==========")
#len function 
h=open("text4.txt","r")            #when we use len function .we use "r"          
data_read=h.read()
total_count=len(data_read)
print(total_count)
h .close()

print("=-=-=-==-=-=-=-=-=-=-=-")
#read line 

p=open("text4.txt","r")                                   #in read line we can only use the "r" not "w" 
print(p.readline())                   # read 1 line      
print(p.readline())              #read 2 line

p.close()                                       # it is agood praticse when we closing the file .







