"""def compute (x):
    return 3*x+1
print(compute(15))"""

"""#lambda
a=lambda x : 3*x+1
print(a(15))"""

"""y=lambda k:k.upper()
print(y("kannada"))"""

"""sum=lambda a,b,c:a+b+c
print(sum(12,2,3))"""



"""name=lambda fn,ln:fn.strip().capitalise()"""

"""countries=["india","istrael","","austrilia","iran","","japan"]
a=dict.fromkeys(filter(None,countries))
print(a)"""

"""countries=["india","istrael","","austrilia","iran","","japan"]
def value(x):
    return x.strip()
c=list(filter(value,countries))
print(c)"""

"""countries=["india","istrael","","austrilia","iran","","japan"]
a=lambda x:x.strip()
c=list(filter(None,countries))
print(c)"""


"""a=[int(x)for x in range(1,11)]
print(a)
d=list(filter(lambda x :x%2==0,a))
print(d)"""


"""a=[int(x)for x in range(1,11)]
print(a)
def even(x):
    return x%2==0
d=list(filter(even,a))
print(d)"""

# map 
"""a=[1,2,3,4]
b=[4,6,7,8]
c=list(map(lambda x,y:x+y,a,b))
print(c)

a=[1,2,3,4]
b=[4,5,6,7]
d=list(map(lambda x,y:x+y,a,b))
print(d)

a=[1,2,3,4]
b=[4,5,6,7]
def sum(a,b):
    return a+b
d=list(map(sum,a,b))
print(d)

b=[4,5,6,7]
d=list(map(lambda x:x**2,b))
print(d)

from functools import reduce
a=[5,10,15,20,25]
def add(a,b):
    return a+b
s=reduce(add,a)
print(s)

from functools import reduce
a=[5,10,15,20,25]
s=reduce(lambda x,y:x+y,a,10)
print(s)"""

sum=0
for i in range(1,4):
    for j in range (1,4):
    
        
        









       





































           
