#Second largest element in array.
def sec_larg_el(lst):
    Largest=Second_largest=float('-inf')
    if len(lst)<2 :
        print("There is no second largest element.")
    else:
        for x in lst:
            if x>Largest:
                Second_largest=Largest
                Largest=x
            elif x > Second_largest and x != Largest:
                Second_largest=x
    return Second_largest
lst=[2,6,2,6,8,4,5,34,732,44,77]
print(sec_larg_el(lst))
