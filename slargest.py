n = list(map(int,input().split()))
lar,slar=0,0

for i in n:
    if i>lar:
        slar=lar
        lar=i
    elif(i>slar and i!=lar):
            
            slar=i

print(slar)
