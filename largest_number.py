a=int(input("Enter the first number "))
b=int(input("Enter the second number ")) 
c=int(input("Enter the third number "))
if(a>=b and a>=c):
    print("first number is the largest number ",a)
elif(b>=c):
    print("second number is the largest number ",b)
else:
    print("third number is the largest number ",c)