"""t1=()
print(type(t1))
t1=("om",4.5,56,[1,2,3])
print(t1)


print(len(t1))
print(t1[-1][1])


t2=('om',)
print(type(t2))


tup1='om'
print(type(tup1))
print(tup1[::-1])

t1=('om',4.5,45,[1,2,3],False)
list1=t1
print(list(list1))

l1=[1,2,3,4]
print(tuple(l1))


print(t1[-4:-3])

t3=tuple(range(5,51,5))
print(t3)

t4=tuple(range(7,71,7))
print(t4)

t1=(1,2,3)
t2=(4,5,6)
t3=t1+t2  # "+": concatination
print(t3)

t=(10,20,30,40,20,10,50)
print(t.count(10))

print(max(t))
print(min(t))


print(t.index(30))

t=(100,200,55,22,78)
t1=sorted(t)
print(t1)

 
#tuple packing and unpacking

#packing
a=10
b=20
c=30
t=a,b,c
print(t)

t1="r"
t2=2.5
t3=45
t4=t1,t2,t3
print(t4)"""

#unpacking

t4=("o",4.5,45)
a,b,c=t4
print("a:",a,"b:",b,"c:",c)

num1=input("enter your foverite movie:")
num2=input("enter your foverite movie:")
num3=input("enter your foverite movie:")
t=num1,num2,num3
print(t)


s1={}
print(type(s1))

l1=[10,20,30,40,50,50]
t1=(20,30,40,50,60,20)
s1=set(l1)
s2=set(t1)
print(s1)
print(s2)

set1={1,2,3}
set2={4,5,6}
set1.update(set2)
print(set1)


