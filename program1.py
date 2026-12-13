# 1.duplicate elements in list
# lst=[2,3,24,4,2,3,5,3,4,5]
# dup=[]
# for i in lst:
#     if lst.count(i)>1 and i not in dup:
#         dup.append(i)
# print(dup)

## Another Approach -
lst=[2,3,24,4,6,7,89,9,2,3,5,3,4,9,5]
seen=set()
duplicates=set()
for i in lst:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)
print(duplicates)

## List comprehension approach -
# lst=[2,3,24,4,2,3,5,3,4,5]
# duplicates=list(set([x for x in lst if lst.count(x)>1]))
# print(duplicates)
#