"""age=int(input("enter the age:"))
if age>=18:
    print("eligible")
else:
    print("not eligible")


l1=[2,3,0,4,5]
i=int(input("enter the num:"))
if i in l1:
    print("num  is present")
else:
    print("num is not present")

a=20
b=55
c=21
if a>b and a>c:
    print("a is greater")
elif b>a and b>c:
    print("b  is greater")
else c>a and c>b:
    print("c is greater")
"""

#nested is statement

#menu driven program

a=56
b=34
print("1.addition \n2.subtraction \n3.multiplication \n4.division")
choice=int(input("enter your choice:"))
if choice==1:
    print("addition is:",a+b)
elif choice==2:
    print("subtraction is:",a-b)
elif choice==3:
    print("multiplication:",a*b)
elif choice==4:
    print("division:",a//b)
else:
    print("invalid choice")

