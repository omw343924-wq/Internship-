#class

#constructor

#default constructor (no argument)
"""
class employee:
    def __init__(self):
        self.name='om'
        self.salary=90000
    def display(self):
        print("employee name is : ",self.name)
        print("employee salary is : ",self.salary)

emp=employee()
emp.display()

class student:
    def __init__(self):
        self.name='om'
        self.age=18
    def display(self):
        print("student name is : ",self.name)
        print("student age is : ",self.age)

std=student()
std.display()

#parameterized constructor


class empolyee:
    def __init__(self,name,salary ):
        self.name=name
        self.salary=salary
    def display(self):
        print("employee name is : ", self.name)
        print("employee salary is : ",self.salary)

emp=empolyee('raj',45000)
emp.display()


#  inheritance
# single inheritance 

class animal:
    def __init__(self):
        self.name=""

    def show(self):
        print("animal name  {self.name}")

class cat(animal):
    def make_sound(self):
        return "cat sound is meow"
    
c=cat()
c.name='cat'
print(c.name)
print(c.make_sound())



#multiple inheritance

class father:
    def __init__(self):
        self.fname="abc"

    def father(self):
        print(f"father name is :{self.fname}")

class mother:
    def __init__(self):
        self.mname="xyz"

    def mother(self):
        print(f"mother name is :{self.mname}")

class child(father,mother):
    def __init__(self):
        father.__init__(self)
        mother.__init__(self)
        self.cname='ppr'

    def child(self):
        print(f"child name is :{self.cname}")

c=child()
c.father()
c.mother()
c.child()



# multilevel inheritance

class grandfather:
    def __init__(self):
        self.gname="abc"

    def grandfather(self):
        print(f"grandfather name is :{self.gname}")

class father(grandfather):
    def __init__(self):
        grandfather.__init__(self)
        self.fname="xyz"

    def father(self):
        print(f"father name is :{self.fname}")


class child(father):
    def __init__(self):
        father.__init__(self)
        self.cname='ppr'

    def child(self):
        print(f"child name is :{self.cname}")

obj=child()
obj.grandfather()
obj.father()
obj.child()




class empolyee:
    def __init__(self):
        self.name='om'
        self.age=18
    def display(self):
        print(" emloyee name is :",self.name)
        print("employee age is : ", self.age)

emp=empolyee()
emp.display()


class student():
    def __init__(self):
        self.name='raju'
        self.rollno=14
    def display(self):
        print("student name is :  ",self.name)
        print("student rollno is : ",self.rollno)

std=student()
std.display()

class product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def display(self):
        print("product name is : ",self.name) 
        print("product price is :",self.price)

prd=product('himalaya',200)
prd.display()   



class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
        print("employee name is : ",self.name)
        print("employee salary is : ",self.salary)
    
emp=employee("ram",45000)
emp.display()


class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("student name is :",self.name)
        print("student age is : ",self.age)

std=student('ramesh',18)
std.display()


class father:
    def show(self):
        print("this is father")

class son(father):
    def display(self):
        print("this is son")

obj=son()
obj.show()
obj.display()

class father:
    def __init__(self):
        self.name='xyz'

    def display1(self):
        print(f"father name is {self.name}")

class son(father):
    def __init__(self):
        father.__init__(self)
        self.age=15

    def display(self):
        print(f"son  age is {self.age}")

obj=son()
obj.display1()
obj.display()

#hirarchical inheritance 

class father:
    def __init__(self):
        self.fname='xyz'
    def father(self):
        print(f"father name is {self.fname}")

class child1(father):
    def __init__(self):
        father.__init__(self)
        self.cname='ppr'
    def child(self):
        print(f"child name is{self.cname}")

# continue----------------


#hybrid inheritance 

class school:
    def school(self):
        print("this is a school class method ")

class student1(school):
    def show(self):
        print("this is student first method")

class student2(school):
    def show1(self):
        print("this is student second method ")

class student3(student1,school):
    def show2(self):
        student2.show1(self)
        print("this is third method")


s=student3()
s.school()
s.show()
s.show2()


# polymorphism concept

class vehical:
    def display(self):
        print(" ==>class vehical method")

class bus(vehical):
    def display(self):
        super().display()
        print(" ==>this is road transport mode vehical")

b=bus()
b.display()


#Encapsulation 

class parent:
    def __init__(self):
        self.__a=10  #private variable 
        self._b=5    #protected variable
    def details(self):
        print("value of a in parent class is :",self.__a)
        print("value of b in parent class is :",self._b)


class child(parent):
    def __init__(self):
        super().__init__()
    def show(self):
        #pass   # this use for private data access in child class
        print("value of b in child class is :",self._b) 
        
obj=child()
obj.details()
obj.show()



# data abstraction 

from abc import ABC,abstractmethod
class vehical(ABC):
    def __init__(self):
        self.model_name='creata'
        self.year=50

    @abstractmethod
    def details(self):
        pass 

class car(vehical):
    def __init__(self):
        super().__init__()
    def details(self):
       print("model name is :",self.model_name)
       print("year is :",self.year)

obj=car()
obj.details()


# exception handling
# example1
try:
    a=10
    b='sumago'
    c=a+b
except TypeError:
    print("do not add int in string")

# example 2

try:
    print("value of z is ",z)
except NameError:            # use for name type error
    print("variable is not defined")

# exp 3

try:
    a=int(input("enter the num:"))
    b=int(input("enter the num:"))
    c=a/b

except ZeroDivisionError:
    print("do not division")

except ValueError:
    print("do not enter symbol,character")

else:
    print("division is",c)

finally:
    print("always executed")"""
    
# index error

try:
    l=[1,2,3,4,5,6]
    print(l[7])
except IndexError:
    print("5 index is not avb")


# key error

try:
    dict={'name':'sumago','add':'nashik'}
    print(dict['name'])
except KeyError:
    print("does not include this")

# file handling 






