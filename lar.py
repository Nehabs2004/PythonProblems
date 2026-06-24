# LARGEST 
l= [8,5,9,0,3,7,3,6,7,0,1,1,1,1,7]
d={}
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
max1,ele=0,0
for i in d:
    if d[i]>max1:
        max1=d[i]
        ele=i
print(ele)

# output
# 1