def d1():
    print("hello")
    print(1+5)

d1()
d1()
d1()
d1()
d1()




'''Class: A template or blueprint that defines the attributes (variables) and methods (functions) that all instances of that class will have.
Object: A specific instance of a class, holding its own unique set of data values for the defined attributes and the ability to use the defined methods.
class demo:
    greet(s):
        print("hello")
    say(s):
        print("bye")
    

motu=demo()
motu.greet()
'''

'''class d1:
    def greet(s):
        print("hello")
class d2(d1):
    def say(s):
        print("hello")

obj=d2()
obj.say()
obj.greet()'''
'''
class demo:
    def add(self,a=0,b=0):
        print(a+b)

t=demo()
s=demo()
t.add(1,3)
s.add()
'''

'''
def employ(name, age,  Eid, city, salary,experiance):
    print("Name is", name)
    print("age", age)
    print("salary", salary)

employ(name="Raj", age=22, salary=12000, Eid=0,city=0,experiance=0) 
 '''   

'''
def add(a,*b):
    print("a is", a)
    print("b is", b)
    print("sum b",sum(b))
    print("sum a+b",a+sum(b))
add(12,13,14,15,16,17,18)
'''

'''
def person(name, age):
    print("Name is " , name)
    print("Age is", age)
person(age=22, name="sakshi")

'''


'''s1={1,2,3,4}
s2={2,3,4,5}
print(type(s1))
print(s1-s2)
print(s1 is not s2)'''


'''
a="h"
t=dict.fromkeys(d,a)
print(t)
x=t.items()
print(x)
first_key, first_value = next(iter(t.items()))
print(f"{first_key}=>{first_value}")


for key, value in t.items():
    print(key, value)
    break
'''
