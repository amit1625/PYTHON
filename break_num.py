num=(45,56,67,78,89,90,12,34)
x=90
i=0
while i<len(num):
    if(num[i]==x):
        print("found at idx",i)
        break
    else:
        print("finding")
        i+=1
print("end")