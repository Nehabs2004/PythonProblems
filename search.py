
#linear search
# l=[6,1,2,5,3,8,4,9]
# k=1
# for i in l:
#     if k==i:
#         print(i)
#         break
# else:
#     print("not found")
#binary serach
arr=[1,2,5,8,9,10,19]
l,h=0,len(arr)-1
k=15
while l<=h:
    m =(l+h)//2
    
    if arr[m]==k:
        print("found")
        break
    elif arr[m]>k:
        h=m-1
    else:
        l=m+1
else:
    print("not found")

