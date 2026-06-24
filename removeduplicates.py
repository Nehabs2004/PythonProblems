nums = [0,0,1,1,1,2,2,3,3,4]

res = []

for i in nums:
    if i not in res:
        res.append(i)

k = len(res)

while len(res) < len(nums):
    res.append("_")

print(k)
print(res)