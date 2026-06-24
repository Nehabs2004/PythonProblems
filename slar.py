#  SECOND LARGEST 
l= [1,2,2,3,3,3,4,4,4,4,4,5,5,5,55,5,5,5]
d={}
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
max1,ele1=0,0
max2,ele2=0,0

for i in d:
    if d[i]>max1:
        max2=max1
        ele2=ele1
        max1=d[i]
        ele1=i
        
        
    elif d[i]>max2 and d[i]!=max1:
        max2=d[i]
        ele2=i    
print(ele2)

