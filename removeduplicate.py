l =list(map(int,input("Enter the no").split()))
print(l)
res=[]
for i in l:
    if i not  in res:
        res.append(i)
print(res)
   