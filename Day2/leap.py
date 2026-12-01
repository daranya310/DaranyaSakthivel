n=int(input("Enter the number"))
print(n%400==0)
print((" not Leap year","Leap year")[n%4==0 and n%100!=0])
