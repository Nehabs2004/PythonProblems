n = list(map(int,input().split()))
lar,count=0,0

for i in n:
    if i>lar:
       
        lar=i
        count+=1

print(count)
