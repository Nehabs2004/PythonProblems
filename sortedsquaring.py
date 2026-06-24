nums = [-4,-1,0,3,10]
i=0
j=len(nums)-1
res=[0]*len(nums)
for k in range(len(nums)-1,-1,-1):
    if abs(nums[i])>abs(nums[j]):
        res[k]=nums[i]**2
        i+=1
    else:
        res[k]=nums[j]**2
        j-=1
print(res)
