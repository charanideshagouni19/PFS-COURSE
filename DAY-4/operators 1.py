Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
8&9
8
12&13
12
>>> 7&14
6
>>> 7|14
15
>>> 7^14
9
>>> 2<<4
32
>>> 32>>2
8
>>> # input formating
>>> #int, float,str,list,tuple,dict,bool.
>>> name=input()
xyz
>>> name
'xyz'
>>> #by default input() will take it as string.
>>> name=input("enter the name :")
enter the name :xyz
>>> name
'xyz'
>>> name=input("enter the name:")
enter the name:12345678
>>> name
'12345678'
>>> #inside the function which is written is optional
>>> NO =int(input("enter the numbers:")
...         12,13,1,2
...         
SyntaxError: '(' was never closed
>>> NO =int(input("enter the numbers:"))
...         
enter the numbers:1,2,3,4,
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    NO =int(input("enter the numbers:"))
ValueError: invalid literal for int() with base 10: '1,2,3,4,'
>>> 
