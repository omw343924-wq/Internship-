"""l=int(input("enter the number:"))
b=int(input("enter the number:"))
rectangle=l*b
print("the area is",rectangle)

num1=int(input("enter the value:"))
num2=int(input("enter the value:"))
num3=int(input("enter the value:"))
if num1>num2 and num1>num3:
    print("num1 is large")
elif num2>num1 and num2>num3:
    print("num3 is large")
else:
    print("num3 is large")

num1=int(input("enter the number:"))
quotient=num1//2
remainder=num1%2
print("quotient is",quotient)
print("remainder is",remainder)

membership=int(input("if you have membership then press1:"))
age=int(input("enter your age:"))
if age>=18 or membership==1:
    print("eligible for club")
else :
    print("not eligible for club")

cgpa=float(input("enter your cgpa:"))
backlog=int(input("enter your backlog:"))
if cgpa>7.5 and backlog<2:
    print("you are eligible")
else:
    print("you are not eligible")


y=int(input("enter number of element you want in tuple"))

for i in range(0,y):
    list1=[]
    list1.append(int(input()))
    tuple1=tuple(list1)


num1=int(input("enter the number:"))
flag =0
for x in tuple1:
    if num1==x:
        print("number is present")
        flag=1
        break
if flag==0:
    print("number is not present")

t=(1,2,3,4,5)
num=int(input("enter the number:"))
if num in t:
    print("number is found")
else:
    print("number is not found")

num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
num3=int(input("enter the number:"))
largest=max(num1,num2,num3)
smallest=min(num1,num2,num3)
print("largest is",largest)
print("smallest is",smallest)

a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
if a>b and a>c:
    print("a is greater")
elif b>a and b>c:
    print("b is greater")
else:
    print("c is greater")

name=str(input("enter the name:"))
i=str(input("enter the find character:"))
if i in name:
    print("character is present")
else:
    print("character is not present")

num=int(input("enter the number:"))      
if num % 2==0:
    print("number is even")
else:
    print("number is odd")

num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
num3=int(input("enter the number:"))
if num1>num2 and num1>num3:
    print("num1 is large")
elif num2>num1 and num2>num3:
    print("num2 is large")
else:
    print("num3 is large")"""


