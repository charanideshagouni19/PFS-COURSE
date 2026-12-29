Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=10
a
10
float(a)
10.0
complex(a)
(10+0j)
str(a)
'10'
list(a)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
set(a)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    set(a)
TypeError: 'int' object is not iterable
bool(a)
True
dict(a)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
b=10.3
int(b)
10
complex(b)
(10.3+0j)
str(b)
'10.3'
tuple(b)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    set(b)
TypeError: 'float' object is not iterable
list(b)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
bool(b)
True
dict(b)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    dict(b)
TypeError: 'float' object is not iterable
c=10+2j
int(c)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
str(c)
'(10+2j)'
list(c)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    list(c)
TypeError: 'complex' object is not iterable
tuple(C)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    tuple(C)
NameError: name 'C' is not defined. Did you mean: 'c'?
set(c)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    set(c)
TypeError: 'complex' object is not iterable
dict(c)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    dict(c)
TypeError: 'complex' object is not iterable
bool(c)
True
s="codegnan"
a="123"
int(s)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    int(s)
ValueError: invalid literal for int() with base 10: 'codegnan'
int(a)
123
float(a)
123.0
float(s)
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    float(s)
ValueError: could not convert string to float: 'codegnan'
complex(a)
(123+0j)
complex(s)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    complex(s)
ValueError: complex() arg is a malformed string
list(s)
['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n']
list(a)
['1', '2', '3']
tuple(a)
('1', '2', '3')
tuple(s)
('c', 'o', 'd', 'e', 'g', 'n', 'a', 'n')
set(a)
{'1', '3', '2'}
set(s)
{'c', 'd', 'o', 'e', 'g', 'n', 'a'}
dict(a)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    dict(a)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
dict(s)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
bool(a)
True
bool(s)
True
l=[1,2,3,4]
int(l)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float(l)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    float(l)
TypeError: float() argument must be a string or a real number, not 'list'
complex(l)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    complex(l)
TypeError: complex() first argument must be a string or a number, not 'list'
str(l)
'[1, 2, 3, 4]'
tuple(l)
(1, 2, 3, 4)
set(l)
{1, 2, 3, 4}
dict(l)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    dict(l)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
bool(l)
True
t=(1,2,34)
int(t)
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
complex(t)
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
str(t)
'(1, 2, 34)'
list(t)
[1, 2, 34]
tuple(t)
(1, 2, 34)
set(t)
{1, 2, 34}
bool(t)
True
dict(t)
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    dict(t)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
dict(1:2, 2:3, 3:4)
SyntaxError: invalid syntax
s=(1,2,3)
a={1,2,3}
int(a)
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    int(a)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(a)
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    float(a)
TypeError: float() argument must be a string or a real number, not 'set'
comple(a)
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    comple(a)
NameError: name 'comple' is not defined. Did you mean: 'compile'?
list(a)
[1, 2, 3]
tuple(a)
(1, 2, 3)
str(a)
'{1, 2, 3}'
dict(a)
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    dict(a)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
bool(a)
True
d={1:2,2:3}
int(d)
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
str(t)
'(1, 2, 34)'
complex(d)
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    complex(d)
TypeError: complex() first argument must be a string or a number, not 'dict'
str(d)
'{1: 2, 2: 3}'
bool(t)
True
list(t)
[1, 2, 34]
tuple(d)
(1, 2)
list(d)
[1, 2]
b=1
int(b)
1
float(b)
1.0
str(b)
'1'
tuple(b)
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    tuple(b)
TypeError: 'int' object is not iterable
list(b)
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    list(b)
TypeError: 'int' object is not iterable
complex(b)
(1+0j)
set(b)
Traceback (most recent call last):
  File "<pyshell#93>", line 1, in <module>
    set(b)
TypeError: 'int' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    dict(b)
TypeError: 'int' object is not iterable
coversation topic
SyntaxError: invalid syntax
# ARITHEMATICAL OPERAT0R
A=10
B=20
A+B
30
B-A
10
A*B
200
B/A
2.0
9/2
4.5
9//2
4
20%10
0
9**2
81
#COMPARISION
#COMPARISION
A<B
True
A>B
False
A==B
False
A!=B
True
A<=B
True
A>=B
False
#ASSIGNMENT OPERATOR
C=10
B=20
A=30
A
30
B
20
C
10
A=B=C=10
A
10
B
10
>>> C
10
>>> A,B=B,A
>>> A,B
(10, 10)
>>> A,B=10,20
>>> A,B=B,A
>>> A,B
(20, 10)
>>> A+=10
>>> A
30
>>> A-=10
>>> A
20
>>> A*10
200
>>> A*=2
>>> A
40
>>> A**=2
>>> A
1600
>>> 1600
1600
>>> A//=2
>>> A
800
>>> #AND OR NOT
>>> A=11
>>> A%2==0 AND A<20
SyntaxError: invalid syntax
>>> A%2=10 and A<20
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
>>> A%2==10 and A<20
False
>>> A%2==10 or A<20
True
>>> a=31
A%2==10 or A<20
True
A=31
A%2==10 or A<20
False
not A%2==0
True
not A%2!=0
False
