print("hello")

arr: lint[int] = [1,3,4,5,2,8,6,7,14,18,9,13,10,12,20,13]

arr.append(66)
arr.extend([21,22,23])
arr.insert(4,6)
arr.remove(66)

print(arr[0], arr[-1])
print(arr[2:])
print(arr[:5])

print('len',len(arr))
print('max',max(arr))
print('min',min(arr))

double = [ x*2 for x in arr ]
print(double)


asstring = [ str(x) for x in arr ]
print(asstring)


pair = (1,8)
tupl = 1,'a',4,'b'
print(pair, tupl )
print('yes' if 'a' in tupl else 'no')

appended = pair + tupl 

stup = ('string')
print(stup)

hash = hash( tuple(tupl) )
#for i,val in enumerate(arr):
print('hash',hash)


# ----- 

dic = { 'x': 123 }
print('x', dic.get('y'))
print(f" x in dict: {'x' in dic}")


keys = dic.keys()
vals = dic.values()
entries = dic.items()
print(keys)


other = { 'y': 456 }
merged = dic | other 
print(merged)
clone = dic.copy()



set = {1,2,3,4,3,2,1}
print(set)

#--- 

def greet(name='Foo'):
    return f"Hello {name}!"



print(greet('tom'))
print(greet())


def createUser(name, age):
    return {'name':name, 'age':age }


createUser('Tom',35)
print( createUser( age=16, name='Icy') )


add = lambda a,b: a + b 
print('add 2 3 = ',add(2,3))


