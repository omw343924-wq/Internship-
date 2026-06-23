#arthmatic
#que1
"""x=10
y=2
print(x+y)

#que2
l=int(input("enter length of rectangle:"))
b=int(input("enetr breagth of rectangle:"))
area=l*b
print("area of rectangle is",area)

#que3
x=2
print("square of number is",x*x)
print("cube of number is",x*x*x)

#que4
num=int(input("enter the number"))
quotient=num//2
remainder=num%2
print("quotient is",quotient)
print("remainder is",remainder)

#que5
hour=int(input("enter the hour"))
min=hour*60
print("min is",min)

#comparision
#que1
x=5
y=4
if x==y:
    print("x is equal to y")
else:
    print("x is not equal to y")

#que2
x=int(input("enter the num"))
y=int(input("enter the num"))
if x>y:
    print("x is large")
else:
    print("y is large")

    #que3

    x=int(input("enter the number"))
    y=int(input("enter the number"))
    z=int(input("enter the number"))
    if x>y and x>z:
        print("x is a large")
    elif y>x and y>z:
        print("y is a large")
    else:
        print("z is a large")

#que4
marks=int(input("enter the marks"))
if marks>40:
    print("pass")
else:
    print("fail")

#que5
age=int(input("enter the age"))
if age>=18:
     print("eligible")
else:
     print("not eligible")

#assigment
x=6
y=7
x+=y
print(x)
x-=y
print(x)
x*=y
print(x)
x/=y
print(x)

#que3
bal1=2000
bal1+=100
print(bal1)
bal1-=100
print(bal1)
bal1*=222
print(x)
bal1/=200
print(x)

#logical
#que1
cgpa=float(input("enter your cgpa"))
if cgpa>7.5:
    print("eligible for cgpa")
else:
    print("not eligible for cgpa")
num=int(input("enter your backlog number"))
if num<2 and cgpa>7.5:
    print("eligible for placement")
else:
    print("not eligible for placement")

    #que2
    num=int(input("if you have membership then press 1:"))
    age=int(input("enter your age:"))
    if age>18 or num==1:
        print("eligible for club")
    else:   
        print("not eligible for club")

    #membership 

    #que1
name=input("enter the name:")
num=input("enter a character:")
if num in name:
    print("character is present")
else:
    print("character is not present")

    #que2

    name=['om','yuvraj','aditya','pratik']
    str=input("enter the name:")
    if str in name:
        print("present student name")
    else:
        print(" not present  student name")

        #que3

tup1=(1,2,3,4)
num=int(input("enter the number:"))
if num in tup1:
    print("number present in tuple")
else:
    print("number not present in tuple")

    #identity
l1=list(input("enter the list:"))
l2=list(input("enter the list:"))
if l1==l2:
    print("variable are same")
else:
    print("variable are not same")
    print(l1 is l2

l1=list(input("enter the list:"))
l2=list(input("enter the list:"))
if l1==l2:
    print("l1 is equal to l2")
else:
    print("l1 is not equal to l2")

    #intermediate level

num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
num3=int(input("enter the number:"))
largest=max(num1,num2,num3)
smallest=min(num1,num2,num3)
print("largest is",largest)
print("samllest is",smallest)


#challenge

#que2

num=int(input("enter the number:"))
if num % 2==0:
    print("number is even")
else:
    print("number is odd")


#assigment 2

name="python program"
print(len(name))

print(name[0])
print(name[13])

word=input("enter  the word:")
check=input("enter the name:")
if word in check:
    print("word is present")
else:
    print("word is not present")


print(name.upper())
print(name.lower())


name="python program"
print(name[::-1])

print(name.count('a'))
print(name.count('e'))
print(name.count('i'))
print(name.count('o'))
print(name.count('u'))

check=input("enter the character:")
print(name.count(check))

#intermediate

str1=input("enter the name:")
rev=str1[::-1]
if str1==rev:
    print(" it is palindrome")
else:
    print("it is not palindrome")

name=input("enter the name:")
print(name.strip())

sentance="i am student of sumago info.tech"
print(sentance)

n=sentance.replace("student",'employe')
print(n)

str="hello sumago!"
print(str)

print(str.startswith('hello'))
print(str.endswith('!'))


text=input("enter the str:")
digit=""
for ch in text:
    if ch.isdigit():
        digit+=ch
        print("digit",digit)

str="my project on ecobin"
print(str)

print(str.index('on'))

sentance="i am student of gp bramhpuri and i am curently study in sumago info.tech"
print(sentance)
word=input("enter the word:")
print(sentance.count(word))

#list and tuple

my_list=[]
print(my_list)

print(my_list[2])
      
print(len(my_list))

if my_list==0:
    print("list is empty")
else:
    print(my_list)

y_list=[10,20,30,40,50]
print(y_list)

y_list[1]=200
print(y_list)

y_list.append(600)
print(y_list)

y_list[2]=300
print(y_list)

y_list.remove(600)
print(y_list)

y_list.pop(0)
print(y_list)

l1=[10,20,30,40,50]
print(l1)
total=sum(l1)
avg=total/len(l1)
print("sum:",total)
print("avg:",avg)

l2=[8,2,15,1,9]
print(l2)
largest=max(l2)
smallest=min(l2)
print("largest",largest)
print("smallest",smallest)

sports=['criket','football','hockey','football','tenise']
print(sports)
print(sports.count('football'))

list_l1=[1,2]
list_l2=[3,4]
y=list_l1+list_l2
print(y)

list=[10,20,[300,400,[5000,6000],500],30,40]
print(list)

list[2][2].append(7000)
print(list)

num=[23,34,'hello',32,56]
print(len(num))


print(num[::-1])

l5=[5,10,15,20,25,50,20]
l5[3]=200
print(l5)


#tuple  assigment

tup=(2,3,4,5,6)
print(tup)

tup1=(10,20,30,40)
print("first element:",tup1[0])
print("last element:",tup1[-1])

tup3=(30,40,50,60,60)
print(tup3.count(60))

print(len(tup3))


n=list(tup3)
n.append(200)
print(n)


tup4=(2,3,0,8,5)
largest=max(tup4)
smallest=min(tup4)
print("largest:",largest)
print("smallest:",smallest)

v=sum(tup3)
print(v)


tup5=(10,20,30,40)
i=int(input("enter the element:"))
if i in tup5:
    print("element is present")
else:
    print("element is not present")


tup6=('om',4,5.5)
a,b,c=tup6
print("a:",a,"b:",b,"c:",c)

nested_tuple=((20,30),(40,50),(60,70))
print(nested_tuple[0])
print(nested_tuple[1][0])
print(nested_tuple[2][1])


#sets assigment

fruite={'apple','mango','bananna','orange'}
print(fruite)

colour={'red','yellow','blue','orange'}
n=input("enter the element:")
print(len(n))

s1={30,40,50}
s1.add(60)
print("updated set",s1)

lan={'python','java'}
lan.add('c++')
lan.add('javascript')
print(lan)

num={100,200,300,400}
num.remove(300)
print(num)

fruite={'apple','mango','bananna'}
name=input("enter the name:")
if name==fruite:
    print("name is present")
else:
    print("name is not present")

s={10,20,30,40,50}
s.clear()
print(s)

s1={1,2,3,4}
s2={3,4,5,6}
n=s2.union(s1)
print(n)

a={10,20,30,40}
b={30,40,50,60}
intersection_set=a.intersection(b)
print(intersection_set)

a={1,2,3,4,5}
b={4,5,6,7}
v=a-b
print(v)

a={1,2,3,4}
b={3,4,5,6}
r=a.symmetric_difference(b)
print(r)


s1=[10,20,30,10,20,40,50]
n=set(s1)
print(n)


python={'om','yuvraj','aditya','vijay'}
java={'om','kartik','pratik','naitik'}
comman=python.intersection(java)
print(comman)

a={1,2,3}
b={1,2,3,4,5}
result= a.issubset(b)
print(result)


x={1,2,3,4,5}
y={2,3}
r=x.issuperset(y)
print(r)

emp1={"pyt","java","c++"}
emp2={"pyt","c","html"}
result=emp1.intersection(emp2)
print(result)

sentance='i am student of sumago info.tech'
print(sentance.count('a'))
print(sentance.count('e'))
print(sentance.count('i'))
print(sentance.count('o'))
print(sentance.count('u'))

#dict assigment

dict1={'name':'john','age':25,'city':'mumbai'}
print(dict1)

student={'name':'om','course':'full stack python'}
print(student)

student['email']='omw343824@gmail.com'
print(student)

print(student.update({'age':21}))
print(student)

d1={'name':'om','age':21,'course':'java'}
d1.pop('course')
print(d1)

print(len(d1))

if ('salary') in d1:
    print("it is exist")
else:
    print("it is not exist")

    print(d1.keys())

    print(d1.values())

    print(d1.items())

    student={'a':45,'b':55,'c':88}
    highest=max(student)
    lowest=min(student)
    print("highest is",highest)
    print("lowest is",lowest)

    d={'laptop':66000,'mouse':400,'keyboard':750}
    print(sum(d.values()))

    d3={'table':3000,'chair':2000}
    d5={'mouse':800,'keyboard':950}
    d3.update(d5)
    print(d3)
    
    square={}
    for i in range(1,11):
        square[i]=i*i
    print(square)
        

    numbers='om waghmare'
    freq={}
    for i in numbers:
        freq[i]=numbers.count(i)
    print(freq)

    std1={"om":90,"yuvii":85,"adi":88}
    swap={}
    for value,key in std1.items():
    print(value,key)
    
    #if-else assigment

name=input("enter user name:")
age=int(input("enter user age:"))
no=int(input("enter user contact:"))
id=input("enter user email:")
if age>=18:
    print("user are eligible")
else:
    print("user are not eligible")

balance=int(input("enter the amount:"))
deposite=int(input("enter deposite value:"))
total_bal=balance+deposite
print(total_bal)

bal=int(input("enter the amount:"))
withdraw=int(input("enter the withdraw:"))
total_amount=bal-withdraw
print(total_amount)

total_balance=100000
print(total_balance)


#if-else

num=int(input("enter the number:"))
if num<0:
    print("number is negative")
else:
    print("number is positve")

n=int(input("enter the number:"))
if n%2==0:
    print("num is even")
else:
    print("num is odd")

n1=int(input("enter the num:"))
if n1%5==0:
    print("it is divisible of 5")
else:
    print("it is not divisible of 5")


age=int(input("enter the age:"))
if age>=18:
    print("eligible for vote")
else:
    print("not eligible for vote")

n1=int(input("enter the number:"))
n2=int(input("enter the number:"))
if  n1>n2:
    print("n1 is greater")
else:
    print("n2 is greater")

l=1,2,5,7,0
if 0 in l:
    print("it is present")
else:
    print("it is not present")

year=int(input("enter the year:"))
if year%4==0:
    print("leap year")
else:
    print("not leap year")


char=input("enter the character:")
print(char.count('a'))
print(char.count('e'))
print(char.count('i'))
print(char.count('o'))
print(char.count('u'))

num=int(input("enter the num:"))
if num%2==0 and num%3==0:
    print("both divisible ")
else:
    print("not both divisible")

num=int(input("enter the number:"))
if num%10==0:
    print("mulitiple is 10")
else:
    print("multiple is not 10")

n1=int(input("enter the number:"))
if n1==0:
    print("number is zero")
elif n1>0:
    print("number is positive")
else:
    print("number is negative")

a=20
b=55
c=21
if a>b and a>c:
    print("a is greater")
elif b>a and b>c:
    print("b  is greater")
else:
    print("c is greater")

marks=int(input("enter student marks:"))
if marks>=75:
    print("student pass with distination")
elif marks>=40:
    print("student is pass")
else:
    print("student is fail")

u=int(input("enter use units:"))
if(u<=100):
    
    print(u*10)
elif (u>100 and u<=300):  
    
    print(u*12)  
else:
    print(u*15)


salary=int(input("enter your salary:"))
years=int(input("enter your years of service:"))
if salary<=30000 and years<=15:
    print("the bonus is 1000")
elif salary>=30000 and years==25:
    print("the bonus is 2500")
else:
    print("the bonus is 5000")

amount=int(input("enter your purchase amount:"))
if amount > 10000:
    discount=amount*0.20
elif amount > 5000:
    discount=amount*0.10
elif amount > 2000:
    discount=amount*0.05
else:
    discount=0

final_amount=amount-discount
print("orignal amount:",amount)
print("discount amount:",discount)
print("final_amount:",final_amount)

u=int(input("enter your use units:"))
i=int(input("Enter starting unit:"))
if i in range(100):
    print(u*5)
elif i in range(300):
    print(u*7)
else:
    print(u*10)

exp=int(input("enter your experience:"))
if exp>10:
    print("bonus is 20%")
elif exp>5:
    print("bonus is 10%")
else:
    print("bonus is 5%")


age=int(input("enter your age:"))
salary=float(input("enter your salary:"))
credit_score=int(input("enter your credit_score:"))

if age>=21 and salary>=25000 and credit_score>=700:
    print("eligible")
else:
    print("not eligible")


years=int(input("enter your age years:"))
i=int(input("enter start range:"))
if i in range(12):
    print("child ticket price rupees 100")
elif i  in range(60):
    print("adult ticket price rupees 250 ")
else:
    print("senior  citizen ticket prize rupees 150")



precentage=float(input("enter your per:"))
if precentage>=90:
    print("full scholrship")
elif precentage>=75:
    print("50 precent scholarship")
elif precentage>=60:
    print("25 precent scholarship")
else:
    print("no scholarship")

username=input("enter your username:")
password=int(input("enter your password:"))
if username=='om' and password==1010:
    print("login sucssesfuly")
elif password!=1010:
    print("invalid password")
else:
    print("username not found")
    

bmi=float(input("enter your bmi:"))
if bmi<18.5:
    print("underweight")
elif bmi>18.5 and bmi<24.9:
    print("normal")
elif bmi>25 and bmi<29.9:
    print("overweight")
else:
    print("obese")

   

income=int(input("enter your income:"))
i=int(input("enter the starting value:"))
if income<=250000:
    print("no tax")
elif i in range(500000):
    print("5 precent tax")
elif i in range(1000000):
    print("20 precent tax")
else:
    print("30 precent tax")

order=int(input("enter the order:"))
if order>=1000:
    print("free dilvery")
elif order>=500:
    print("50 ruppess dilvery charges")
else:
    print("100 ruppess dilvery charges")



book=input("enter the book name:")
l1=['java programming','python programming','c programming','c++ programing','css programming']
if book in l1:
    print("book issued succesfully")
else:
    print("book is not issued")


days=int(input("enter the late days:"))
a=days*10
print(a)


#loops assignment

n=6
for i in range(n):
    print(i)


#while loop

i=10
while i<=10:
    print(i)
    i+=1


i=1
while i<=50:
    if i%2==0:
        print(i)
    i+=1

#1
i=1
while i<=10:
    print(i)
    i+=1




#3
i=1
while i<=50:
    if i%2!=0:
        print(i)
    i+=1

#4
i=1
sum=0
while i<=10:
    sum=sum+i
    i+=1
print("sum=",sum)

#5
a=int(input("enter the number :-"))
i=1
while i<=10:
    print(a*i)
    i+=1
 

 #6
b=int(input("enter a number"))
count=0
while b>0:
    b=b//10
    count=count+1
print("number of digit=",count) 

#7
no=int(input("enter a number:-"))
rev=0
while(no>0):
    digit=no%10
    rev=rev*10+digit
    no=no//10
print("reverse of number:-",rev)


#8
a=int(input("enter a number:-"))
fact=1
i=1
while i<=a:
    fact=fact*i
    i+=1
print("factorial is=",fact)


#9
i=1
while i<=10:
    if i==6:
        break
    else:
        print(i)
        i+=1




#function assigment

def add_numbers(a,b):
    return a+b
result=add_numbers(5,5)
    
print(result)

def is_even(num):
    if num%2==0:
        return True
    else:
        return False
num=int(input("enter the number : "))
if (is_even(num)):
    print("even")
else:
    print("odd")


def find_square(n):
    sqaure=n*n
    return sqaure
num=int(input("enter the number :"))
result=find_square(num)
print("square of ", result)

def greet():
    print('hello om')

greet()


def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
print(factorial(5))



def max_of_two(a,b):
    if a>b:
        return a
    else:
        return b
    
num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
largest=max_of_two(num1,num2)
print(largest)




def count_vowels(s):
    vowels='AEIOUaeiou'
    count=0
    for char in s:
        if char in vowels:
            count+=1
    return count

a=input("enter a string:-")
c=count_vowels(a)        
print("number of vowels=",c)



#lambda function assigment 

sqr=lambda x: x*x
print(sqr(3))

cube=lambda y: y*y*y
print(cube(2))

sum=lambda x,y:x+y
print(sum(5,5))

product=lambda x,y:x*y
print(product(4,2))

def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

print(factorial(5))

string=lambda name:name[::-1]
print(string('om'))

# vowels=lambda str: str,vowels(aeiou)
# print(vowels('sanket'))

count_vowels=lambda s:sum (1 for char in s if char in 'aeiou')
print(count_vowels('hello world'))



#basic 

num=lambda name:name
print(num("hello world.!!"))

num1=lambda name:name
print(num1('om'))


# constructor assigment

class student:
    def __init__(self):
        self.name='raj'
        self.age=18
    def display(self):
        print("student name is :",self.name)
        print("student age is :",self.age)

std=student()
std.display()

class employee:
    def __init__(self):
        self.name='abc'
        self.emp_id=8788
        self.salary=45000
    def display(self):
        print("employee name is :",self.name)
        print("employee emp_id is :",self.emp_id)
        print("employee salary is :",self.salary)

emp=employee()
emp.display()


class car:
    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
    def display(self):
        print("the car brand is :",self.brand)
        print("the car model is :",self.model)
        print("the car price is :",self.price)

cr=car('bmw','thar',2500000)
cr.display()
        


class book:
    def __init__(self):
        self.title='python programming'
        self.author='van rossom'
        self.price=250
    def display(self):
        print("the book title is :",self.title)
        print("the book author is :",self.author)
        print("the book price  is :",self.price)

info=book()
info.display()

class rectangle:
    def __init__(self):
        self.length=2
        self.breath=4
        self.area=self.length*self.breath
    def display(self):
        print("the area of rectangle is :",self.area)

ar=rectangle()
ar.display()

class circle:
    def __init__(self):
        self.radius=3.14
    def display(self):
        print("the area of circle is :",self.radius)

crl=circle()
crl.display()

class mobile:
    def __init__(self):
        self.brand='realme'
        self.model='narzo'
        self.ram=256
        self.price=15000
    def display(self):
        print("the mobile brand is :",self.brand)
        print("the mobile model is :",self.model)
        print("the mobile ram is :",self.ram)
        print("the mobile price  is :",self.price)

mob=mobile()
mob.display()


class bankaccount:
    def __init__(self):
        self.a_number=8080256341
        self.holder='person'
        self.balance=55000
        

    def display(self):
        print("the a_number is :",self.a_number)
        print("the holder is :",self.holder)
        print("the balance  is :",self.balance)

    def deposite(self):
        self.balance+=1000
        print("after the deposite is :",self.balance)
    def withdraw(self):
        self.balance-=1000
        print("the withdraw is:",self.balance)
    def check_balance():
        self.balance==55000
        print("the check_balance is :",self.balance)

bank=bankaccount()
bank.display()
bank.deposite()
bank.withdraw()
bank.check_balance()

class product:
    def __init__(self):
        self.p_id=5
        self.p_name='dove'
        self.quality=1
        self.price=500
        self.stock=55

    def display(self):
        print("the p_id is :",self.p_id)
        print("the p_name is :",self.p_name)
        print("the quality is :",self.quality)
        print("the price  is :",self.price)
        print("the stock is :",self.stock)

    def add_stock(self):
        self.stock+=2
        print("after the add stock:",self.stock)
    def remove_stock(self):
        self.stock-=5
        print("after the remove stock:",self.stock)
    def dis_product(self):
        self.stock1=52
        print("the total stock is :",self.stock1)

pro=product()
pro.display()
pro.add_stock()
pro.remove_stock()
pro.dis_product()

        
class librarybook:
    def __init__(self):
        self.book_id=45
        self.title='tiatanic'
        self.author='vijay'
        self.a_copies=55
    def display(self):
        print("the book id is:",self.book_id)
        print("the book title  is:",self.title)
        print("the book author is:",self.author)
        print("the book a_copies is:",self.a_copies)
    
    def issue_book(self):
        self.a_copies-=2
        print("after the issue book:", self.a_copies)
    def return_book(self):
        self.a_copies+=1
        print("after the return book:",self.a_copies)
    def details(self):
        self.a_copies=53
        print("the detials is :",self.a_copies)

lib=librarybook()
lib.display()
lib.issue_book()
lib.return_book()
lib.details()


# inheritance assigment

class person:
    def __init__(self):
        self.pname='xyz'
    
    def display(self):
        print("person name is :",self.pname)

class student(person):
    def __init__(self):
        person.__init__(self)
        self.s_id=45

    def show(self):
        print("student id is :",self.s_id)

obj=student()
obj.display()
obj.show()


class vehical:
    def __init__(self):
        self.v_avg=45
    def display1(self):
        print(" the vehical avgrege is :-",self.v_avg)

class car(vehical):
    def __init__(self):
        vehical.__init__(self)
        self.c_brand='maruti'
    def show1(self):
        print(" the car brand is :-",self.c_brand)

obj1=car()
obj1.display1()
obj1.show1()
      
class employee:
    def __init__(self):
        self.e_name='ABC'
    def show2(self):
        print(" the employee name is :",self.e_name)

class manager(employee):
    def __init__(self):
        employee.__init__(self)
        self.m_salary=55000
    def display2(self):
        print("manger salary is :",self.m_salary)

obj2=manager()
obj2.display2()
obj2.show2()



class animal:
    def __init__(self):
        self.w_animal='lion','tiger','elephant'
    def display(self):
        print("the animal is :-",self.w_animal)

class dog(animal):
    def __init__(self):
        animal.__init__(self)
        self.d_name='simba'
    def show(self):
        print("the dog name is :-",self.d_name)

obj=dog()
obj.display()
obj.show()

class bankaccount:
    def __init__(self):
        self.b_balance=8500000
    def display1(self):
        print("the bank balance is :",self.b_balance)

class savingaccount(bankaccount):
    def __init__(self):
        bankaccount.__init__(self)
        self.s_account=4578
    def show1(self):
        print("the saving account is :",self.s_account)

obj1=savingaccount()
obj1.display1()
obj1.show1()


# encapsulation assigment

class studentrecord:
    def __init__(self):
        self.__name='xyz'
        self.__marks=85
    def display(self):
        print("the student name is :",self.__name)
        print("student marks is :",self.__marks)

obj=studentrecord()
obj.display()

class employee:
    def __init__(self):
        self.__salary=55500
    def show(self):
        print("the emp salary is:",self.__salary)

class manger(employee):
    def __init__(self):
        employee.__init__(self)
        self.m_name='om'
    def dispaly1(self):
        print("manger name is:",self.m_name)

obj1=manger()
obj1.show()
obj1.dispaly1()


class bankaccount:
    def __init__(self):
        self.__balance=5000000
    def show(self):
        print("bank balance  is :",self.__balance)
    def deposite(self):
        self.__balance+=5000
        print("the deposite is :", self.__balance)
    def withdraw(self):
        self.__balance-=1000
        print("the withdraw is :",self.__balance)

obj=bankaccount()
obj.show()
obj.deposite()
obj.withdraw()

class mobilephone:
    def __init__(self):
        self.__price=15000
    def display2(self):
        print(" mobile phone price is:-",self.__price)

obj1=mobilephone()
obj1.display2()

class ATM:
    def __init__(self):
        self.__balance=21000
    def display5(self):
        print(" the ATM balance is :",self.__balance)

obj5=ATM()
obj5.display5()


# polymorphism assigment

class shape:
    def __init__(self):
        self.width=5
        self.height=2
    def cal(self):
        rectangle=self.width*self.height
        print("the area of rectangle area is : ",rectangle)

    def circle(self):
        self.i=4
        self.r=4
        area=3.14*self.i*self.r
        print("the area of circle is :",area)

    def triangle(self):
        self.base=2
        self.height1=3
        a=0.5*self.base*self.height1
        print("the area of triangle is :",a)
        
obj7=shape()
obj7.cal()
obj7.circle()
obj7.triangle()



class animalsound:
    def __init__(self):
        self.cat='meow'
    def catsound(self):
        print("the cat sound :",self.cat)
    def dogsound(self):
        self.dog='barkss'
        print("the dog sound :",self.dog)
    def cowsound(self):
        self.cow='..'
        print("the cow sound :",self.cow)

obj=animalsound()
obj.catsound()
obj.dogsound()
obj.cowsound()

class payment:
    def __init__(self):
        self.creditcard='avb'
    def display(self):
        print("the credit is avb or not:",self.creditcard)
    def UPIno(self):
        self.upi=555
        print("the UPI number is :",self.upi)
    def Netbanking(self):
        self.netbank=10000
        print("the NetBanking is :",self.netbank)

obj1=payment()
obj1.display()
obj1.UPIno()
obj1.Netbanking()

# Mini project

class school:
    def __init__(self):
        self.sname='jageshwar vidyalya , wadegaon'
        self.totalstudent=450
        self.staff=45
        self.years=25
        self.classes=  5,6,7,8,9,10,11,12
    def schoolinfo(self):
        print("the school name is :",self.sname)
        print("total student in school :",self.totalstudent)
        print("total staff in school :",self.staff)
        print("years of school :",self.years)
        print(" avilable classes in school :",self.classes)

obj2=school()
obj2.schoolinfo()


# exception handling

try:
    a=60
    b=0
    c=a/b

except ZeroDivisionError:
    print("do not divide ")


else:
    print("division of",c)

finally:
    print("allways executed ")

try:
    num=int(input("enter the number :"))
    
except ValueError:
    print("number is not int")

try:
    l=[0,1,2,3,4,5,6,7,8,9]
    print(l[11])

except IndexError:
    print("invalid index")

try:
    dict={'name':'sumago','id':55}
    print(dict['add'])
except KeyError:
    print("do not found")

try:
    a=5
    b='sumago'
    c=a+b
except TypeError:
    print("do not add int in string")

try:
    num=int(input("enter the number :"))
    a=num*num
    print(a)
except ValueError:
    print("it is not in int")

try:
    num=int(input("enter the number :"))
except ValueError:
    print("it is not convert in float")

try:
    tuple=(1,2,5,4,7,8)
    print(tuple[2])
except IndexError:
    print("invalid index")

try:
    l1=[0,1,2,4,5]
    print(max(l1))

except ValueError:
    print("do not max in list")"""

try:
    l2=[1,2,3,4,5]
    print(l2.remove([3]))
except IndexError:
    print("invalid")