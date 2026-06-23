dict1={'name':'sumago','address':['nashik','pune']}
print(dict1)

print(dict1['name'])
print(dict1['address'])
print(dict1['address'][0])
print(len(dict1))


#nested dict

data={1:'om',2:{'a':'python','b':'css'}}
print(data[2])
print(data[2]['a'])
data['price']=200
print(data)
dict1['address']='nashik'
print(dict1)


print(dict1.get('name'))
print(dict1.keys())
print(dict1.values())
print(dict1.items())
dict1.update(data)
print(dict1)
dict1.popitem()#remove last item
print(dict1)
dict1.pop(2)#remove specific
print(dict1)


d=dict1.copy()
print(dict1)
d.clear()
print(d)
