#8
# sort array in ascending order 

arr=[1,3,9,4,6,34,5,6,3,90]
temp =0

print("orginal array ")
for i in range(0,len(arr)):                                  #This creates a sequence of numbers starting from 0 up to len(arr) - 1.
    print(arr[i],end=" ")


# sort array in ascending order 
for i in range(0,len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]>arr[j]:                        # for descendind order = arr[i]<arr[j]
            temp=arr[i]
            arr[i]=arr[j]
            arr[j]=temp

print()

#display the element after sorting 
print("element in sorted order ")
for i in range(0,len(arr)):
    print(arr[i],end=" ")

## Python program to sort an array in ascending order  (shortcut manner)

## Step 1: Take input from the user
#arr = list(map(int, input("Enter numbers separated by space: ").split()))

# Step 2: Sort the array in ascending order
#arr.sort()

## Step 3: Print the sorted array
#print("Array in ascending order:", arr)
