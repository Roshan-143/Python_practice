# 1.duplicate elements in list
lst=[2,3,24,4,2,3,5,3,4,5]
dup=[]
for i in lst:
    if lst.count(i)>1 and i not in dup:
        dup.append(i)
print(dup)