#COUNT USING DICTIONARY

l= [8,5,9,0,3,7,3,6,7,0]
d={}
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)

# output
# {8: 1, 5: 1, 9: 1, 0: 2, 3: 2, 7: 2, 6: 1}