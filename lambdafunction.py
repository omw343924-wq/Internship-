# lambda examples


"""add=lambda a,b:a+b
print(add(20,80))

num=lambda x,y:x if x>y else y
print(num(20,80))




num=int(input("enter the number :"))
a=lambda a:"even" if num%2==0 else "odd"
print(a(num))"""


#filter() and map() functions 

#filter ()

l1=[1,2,3,4,5,6]
even=lambda x: x%2==0
even_list=list(filter(even,l1))
print(even_list)

l2=[1,2,3,4,5,6]
odd=lambda x: x%3==0
odd_list=list(filter(odd,l2))
print(odd_list)


#map()  transforms every element by applying a function

sqr=lambda a:a**2
a=list(map(sqr,l1))
print(a)

# reduce function()  combain all element of an iterable into a single accumlated value

from functools import reduce
add=lambda a,b:a+b
total=reduce(add,l1)
print(total)


