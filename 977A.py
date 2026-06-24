n,k = map(int,input().split())
for i in range(1,k+1):
   
    last = n%10
    if(last!=0):
        n=n-1
    else :
        n=n//10
print(n)
        
        