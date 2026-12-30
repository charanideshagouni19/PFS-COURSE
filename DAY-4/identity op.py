Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indentity operator: refers to the object in the memory.....is:true ,is not:false
l=[1,2,3,4,5]
l
[1, 2, 3, 4, 5]
m=[1,2,3,4,5]
m
[1, 2, 3, 4, 5]
l==m
True
l is m
False
l is not m
True
print id(l)
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
print(id(l))
2815188361408
print(id(m))
2815233808832
n=1
print(n==1)
True
print(n is 1)
True
n is l
False
n=l
n is l
True
print(id(n))
2815188361408
2815188361408
2815188361408
n.append(4)
print(l)
[1, 2, 3, 4, 5, 4]
print(m)
[1, 2, 3, 4, 5]
print(n)
[1, 2, 3, 4, 5, 4]
# input formatting
# input() is used to get information from the user or to take input from the user
name=input()
print()
name=input()
print(name)
xharani
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    xharani
NameError: name 'xharani' is not defined
name=input()
charani
print(name)
charani
name=input("enter your name:")
enter your name:charani
print(name)
charani
name=input(charani)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    name=input(charani)
NameError: name 'charani' is not defined

name=input("charani")
charanicharani
print(name)
charani
mark=input("enter the mark:")
enter the mark:80
print(mark)
80
print(type(mark))
<class 'str'>
mark=int(mark)
80
80
print(type(mark)


90
      
SyntaxError: '(' was never closed
print(type(mark))
      
<class 'int'>
mark=int(input("enter your marks:"))
      
enter your marks:23
print(type(mark))
      
<class 'int'>
price=float(input("enter the prices:")
 price=float(input("enter the prices:"))
            
SyntaxError: '(' was never closed
price=float(input("enter the prices:"))
            
enter the prices:23.4
print(price)
            
23.4
print(type(price))
            
<class 'float'>
#split function :whenever u take multiple inputs split() is used to separate the input into individual values
            
name=input()
            
a d c d 
print(name)
            
a d c d 
name=input().split()
            
a ab df 
print(name)
            
['a', 'ab', 'df']
name=input().split(' ')
            
a ds a s
print(name)
            
['a', 'ds', 'a', 's']
#map function:
            
marks = map(int, input().split())
            
print(marks)
marks = map(int, input().split())
            1 2 3 4
            
SyntaxError: multiple statements found while compiling a single statement
marks = map(int, input().split())
            
1 2 3 3
pint(marks)
            
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    pint(marks)
NameError: name 'pint' is not defined. Did you mean: 'print'?
print(list(marks))
...             
[1, 2, 3, 3]
>>> marks = list(map(float, input().split()))
... print(marks)
...             
SyntaxError: multiple statements found while compiling a single statement
>>> marks = list(map(float, input().split()))
...             
print(marks)
Traceback (most recent call last):
  File "<pyshell#67>", line 1, in <module>
    marks = list(map(float, input().split()))
ValueError: could not convert string to float: 'print(marks)'
>>> marks=list(map(int,input().split()))
...             
1 2 3 
>>> print(marks)
...             
[1, 2, 3]
>>> print(type(marks))
...             
<class 'list'>
>>> marks=tuple(map(int,input().split()))
...             
 1 2 2 2
>>> print(marks)
...             
(1, 2, 2, 2)
>>> print(type())
...             
Traceback (most recent call last):
  File "<pyshell#73>", line 1, in <module>
    print(type())
TypeError: type() takes 1 or 3 arguments
>>> print(type(marks))
...             
<class 'tuple'>
