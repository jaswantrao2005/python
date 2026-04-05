#6

#2D array    = 2 question in notes 

c_num=int(input("enter the colum number "))
r_num=int(input("enter the row number "))

twod_arr=[[0 for col in range(c_num)] for row in range(r_num)]

for row in range(r_num):
    for col in range(c_num):                                                                        
                                           

        twod_arr[row][col] = row*col 
                                                        #[0*0, 0*1, 0*2],  → [0, 0, 0]
                                                        #[1*0, 1*1, 1*2],  → [0, 1, 2]
                                                        #[2*0, 2*1, 2*2],  → [0, 2, 4]
                                                        #[3*0, 3*1, 3*2]   → [0, 3, 6]

print(twod_arr)    