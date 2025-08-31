num=(1,2,4,6,7,9,11,34,56,77,89)
x=11
i=1
for el in num:
    if(el==x):
        print("number found at idx",i)
        break
    i+=1