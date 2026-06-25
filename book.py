l=[2,1,8,2,4,5,2,7,6,6,1,2,4,3,4,7,30]

# price=[]
# for i in range(len(l)-2):
#     price.append(l[i]+l[i+1]+l[i+2])

# print(max(price))

# k = int(input())
# m =0
# for i in range(len(l)-k+1):
#     s=0
#     for j in range(i,i+k):
#         s+=l[j]
#     m =max(m,s)
# print(m)

k = int(input())
s= sum(l[:k])
m=s
for i in range(1,len(l)-k+1):
    s=s-l[i-1]+l[i+k-1]
    m= max(m,s)
print(m)


        