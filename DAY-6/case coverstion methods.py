Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s="python programming"#hansky character
len(s)
18
ord("p")
112
ord("0")
KeyboardInterrupt
ord("0")
48
ord("1")
49
ord("*")
42
ord("17")
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    ord("17")
TypeError: ord() expected a character, but string of length 2 found
ord("7")
55
chr(55)
'7'
chr(112)
'p'
chr(100)
'd'
sorted(s)
[' ', 'a', 'g', 'g', 'h', 'i', 'm', 'm', 'n', 'n', 'o', 'o', 'p', 'p', 'r', 'r', 't', 'y']
max(s)
'y'
min(s)
' '
#case converstion methods
s="python programming"
s
'python programming'
s=pYTHon prOGRmmminG
SyntaxError: invalid syntax
s="pYTHon prOGRmmminG"
S
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    S
NameError: name 'S' is not defined. Did you mean: 's'?
s
'pYTHon prOGRmmminG'
s.upper()
'PYTHON PROGRMMMING'
s.lower()
'python progrmmming'
s.capitalize
<built-in method capitalize of str object at 0x0000025CC69FEB30>
s=pYTHon prOGRmmminG
s.capitalize()
SyntaxError: invalid syntax
s.capitalize()
'Python progrmmming'
s.title()
'Python Progrmmming'
s
'pYTHon prOGRmmminG'
s.swapcase()
'PythON PRogrMMMINg'
s.casefold()
'python progrmmming'
#alignment
s
'pYTHon prOGRmmminG'
s.center(50,'-')
'----------------pYTHon prOGRmmminG----------------'
s.center(50,'*')
'****************pYTHon prOGRmmminG****************'
s.ljust(30,'.')
'pYTHon prOGRmmminG............'
s.rjust(30,'.')
'............pYTHon prOGRmmminG'
'12'.zfill(5)
'00012'
#filling zeroes in the left side part if it hs empty space
"124".zfill(5)
'00124'
"123456".zfill(5)
'123456'
s
'pYTHon prOGRmmminG'
s.find('p')
0
s.find('a')
-1
# find: go to give the index values if the element is not present it gives the minus(-1) values
s.rfind('p')
7
s.index('p')
0
s.rindex('p')
7
s.index('z')
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    s.index('z')
ValueError: substring not found
#in index value is it not going to give any value
s.count("p")
2
s.count('0')
0
s.count("i")
1
# count is going to give the no of times the letter as been repeated
s='           python programming            '
#strip is going to use to remove the spaces
s.lstrip()
'python programming            '
s.rstrip()
'           python programming'
s.strip()
'python programming'
#replace
s
'           python programming            '
s="python programming"
s.replace('o','*')
'pyth*n pr*gramming'
s.replace('l','2')
'python programming'
#replace:is going to use replace the single character
s.replace("python","java")
'java programming'
s.maketrans("aeiou","12345")
{97: 49, 101: 50, 105: 51, 111: 52, 117: 53}
s.translate(s.maketrans("aeiou","12345"))
'pyth4n pr4gr1mm3ng'
#translate is going to replace the sequence of characters rather than writing every time again and again
#encoding and decoding
# decoding is used to convert bytes in string where as encoding means converting string into bytes
s="cafe 😊😊"
s.encode()
b'cafe \xf0\x9f\x98\x8a\xf0\x9f\x98\x8a'
b'cafe \xf0\x9f\x98\x8a\xf0\x9f\x98\x8a'.decode()
'cafe 😊😊'
s="java,c,c++,python,mysql"
s.split(',')
['java', 'c', 'c++', 'python', 'mysql']
s.split
<built-in method split of str object at 0x0000025CC6A00830>
s.split(",",2)
['java', 'c', 'c++,python,mysql']
s.rsplit(',',2)
['java,c,c++', 'python', 'mysql']
p=""" multi
line
command"""
p.splitlines()
[' multi', 'line', 'command']
l='java', 'c', 'c++', 'python', 'mysql']
SyntaxError: unmatched ']'
l=['java', 'c', 'c++', 'python', 'mysql']
''.join(l)
'javacc++pythonmysql'
' '.join(l)
'java c c++ python mysql'
'-'.join(l)
'java-c-c++-python-mysql'
'@'.join(l)
'java@c@c++@python@mysql'
#partition
s
'java,c,c++,python,mysql'
s.partition(',')
('java', ',', 'c,c++,python,mysql')
s.partition('c')
('java,', 'c', ',c++,python,mysql')
s.rpartition('c')
('java,c,', 'c', '++,python,mysql')
#partitioning means containing 3 parts left, right, middle parts
#string testing method
s='operators.py'
s.isupper()
False
s.lower()
'operators.py'
s.islower()
True
>>> s.startswith('op')
True
>>> s.startswith('py')
False
>>> s.endswith('on')
False
>>> #isnumeric=roman numbers /isdigit=power /isdecimal= plane numbers
>>> s.istitle()
False
>>> 'my_var'.isidentifier()
True
>>> 'my@var'.isidentifier()
False
>>> 'my_@ar'.isidentifier()
False
>>> a.isnumeric()
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    a.isnumeric()
NameError: name 'a' is not defined
>>> a
Traceback (most recent call last):
  File "<pyshell#108>", line 1, in <module>
    a
NameError: name 'a' is not defined
>>> a="12344"
>>> a.isnumeric()
True
>>> a
'12344'
>>> a.isalpha()
False
>>> a.isalnum()
True
>>> a.isspace()
False
>>> '    '.isspace()
True
