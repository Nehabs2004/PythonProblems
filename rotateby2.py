l=list(map(int,input().split()))

temp=l[0]
temp2=l[1]
for i in range(len(l)-2):
    l[i]=l[i+2]
l[-1]=temp
l[-2]=temp2
print(l)

