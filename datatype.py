#string
name="python tutorial"
print("name is the",name)

print(name[2:6])
print(name[:6])
print(name[0:])
print(name[::2])
print(name[::-1])
print(len(name))
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.count('o'))
print(name.index('u'))
print(name.strip())
print(name.rstrip())
print(name.lstrip())
n=name.replace('python','html')
print(n)
print(name.isalpha())
print(name.isdigit())
print(name.startswith('a'))
print(name.endswith(""))

text="""my name is om
i am study in sumago
i am student of full stack pyt"""
print(text)

print(name[3])
print(name[-2])


#list 

l1=['scorpio','thar','bmw']
print(l1,type(l1))

print(l1[2])
print(l1[1:3])
l2=[ ["java","python"], ["spring","django"]
]
print(l2[0][1])

l2=['apple','mango']
l1.append('alto')
print(l1)
l1.extend(l2)
print(l1)
l1.insert(2,'kiwi')
print(l1)

l1.pop()
print(l1)
l1.remove('alto')
print(l1)

l1.sort()
print(l1)
l1.reverse()
print(l1)
list1=l1.copy()
print(list1)
list1.clear()
print(list1)