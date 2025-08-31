def show(n):
    print(n)
show(5)  #5,4,3,2,1
print("end")

#recursive function
def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)
show(5)