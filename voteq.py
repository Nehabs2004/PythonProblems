#ELECTION Q
n=int(input())
votes = list(map(int, input().split()))
age=list(map(int, input().split()))
c=[0]* max(votes)
for i in range(n):
    if age[i]>=18:
        c[votes[i]-1]+=1
# print(c)
# m=max(c)
# print(c.index(m)+1)
temp=sorted(c,reverse=True)
if temp[0]==temp[1]:
    print(-1)
else:
    print(c.index(temp[0])+1)