my_list=[2,5,7,2,9,5,6]
my_list.sort()
n=int(input("enter the number to search "))
left = 0
right =len(my_list)-1
flag = -1
while left<=right:
    mid =(left+right) //2
    
    if my_list[mid] == n:
        flag = mid
        break

    elif my_list[mid] < n:
        left=mid+1  
    else:
        right = mid-1
        
if flag != -1:
    print("found")
else:
    print("not found")
        