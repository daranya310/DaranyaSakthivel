x=int(input("Enter the Number:"))
y=int(input("Enter the number:"))
while y!=0:
    x,y=y,x%y
gcd=x
print(gcd)
print(("False","True")[x==1])
