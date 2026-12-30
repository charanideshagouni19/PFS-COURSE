Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# MEMEBER SHIP OPERATOR CONSIST STR ,LIST, TUPLE, SET, DICT.IT IS ALL ABOUT IN OR NOT IN
S ='PYTHON PROGRAMMING'
'PYTHON'in s
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    'PYTHON'in s
NameError: name 's' is not defined. Did you mean: 'S'?
PYTHON'in S
SyntaxError: unterminated string literal (detected at line 1)
'PYTHON'in S
True
'M'in S
True
'Y'not in S
False
L=[1,2,3,4]
2 in S
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    2 in S
TypeError: 'in <string>' requires string as left operand, not int
2 in S
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    2 in S
TypeError: 'in <string>' requires string as left operand, not int
2 in L
True
4 not in L
False
>>> T=(1,2,3,4)
>>> 1 in T
True
>>> 4 not in T
False
>>> S={1,2,3,4}
>>> 2 in S
True
>>> DICT={1:2,2:3}
>>> 1 in DICT
True
>>> 3 in DICT
False
>>> L=[1,2,3,4]
>>> M=[1,2,3,4]
>>> L==M
True
>>> 1 is M
False
>>> ID(1)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    ID(1)
NameError: name 'ID' is not defined. Did you mean: 'id'?
>>> id(1)
140713801687976
>>> id(M)
2496661911808
>>> id(n)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    id(n)
NameError: name 'n' is not defined
>>> n
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    n
NameError: name 'n' is not defined
