#function 

#non parameterized function

"""def student():
    name='om'
    age=18
    print(f"name is : {name}")
    print(f"age is :  {age}")

student()    #function call

#parameterised function

def student(name,age):
    print(f"name is : {name}")
    print(f"age is : {age}")

student('om',18)


#positional argument(the positon is fix in positional)

student(13,'om')

#keyword argument ( passed by parameter name)

def student(name,age):
    print(name,age)

student(age=18,name='om')

#default argument ( parameters with fallback values)


def student(name,age=18):
    print(f"name is {name}")
    print(f"age is {age}")

#student('om')
#student('oma',19)
student(name='om',age=17)


#variable length argument(use *argu s and **kargus  when the number of argument isn,t known in advance)

#  *args
def numbers(*args):
    for i in args:
        print(i)

#numbers(1,2,3,4,5,6,7,8,9)
numbers(1,2,3,'om')

def information(name,*args):
    print("name is ", name)
    if i in args:
        print(i)

print('om',10,25)

def addition(*args):
    total=0
    for n in args:
        total+=n
    print("total is  :  ", total)

addition(1,2,3,4,5,6,7,8,9,10)"""


#  **kwargs (**keyword argument )

def student(name,**kwargs):
    print("name is ", name)
    for k,v in kwargs.items():
        print(f"{k}==>{v}")
student(name='om',sub1=98,sub2=85)

