#longest subarray and length<=k

arr=[2,5,1,6,1,2,4,3,7,4,3]
k=10
l,r,m,s=0,0,0,0
while r<len(arr):
    s+=arr[r]
    while s>k:
        s-=arr[l]
        l+=1
    length= (r-l)+1
    
    m=max(m,length)
    r+=1
print(m)
