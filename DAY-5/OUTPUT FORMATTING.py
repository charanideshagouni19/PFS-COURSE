Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Evalve()
l=eval(input())
[1,2,3,4,8.9,"codegnan",[1,2],(1,3),{1,2}]
l
[1, 2, 3, 4, 8.9, 'codegnan', [1, 2], (1, 3), {1, 2}]
l=eval(input())
(1,2,3)
l
(1, 2, 3)
l=eval(input())
{1,2,3}
l
{1, 2, 3}
l=eval(input())
{1:2,2:3,3:4}
l
{1: 2, 2: 3, 3: 4}
l=eval(input())
TRUE
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    l=eval(input())
  File "<string>", line 1, in <module>
    __import__('idlelib.run').run.main(True)
NameError: name 'TRUE' is not defined. Did you mean: 'True'?
l=eval(input())
True
l
True
#paking and unpacking
x,y,z=list(map(intt,input().split())
           12 13 14
           
SyntaxError: '(' was never closed
x,y,z=list(map(intt,input().split())
           12 13 14
           
SyntaxError: '(' was never closed
x,y,z=list(map(intt,input().split())
           12 13 14

  
SyntaxError: invalid syntax. Perhaps you forgot a comma?
x,y,z=list(map(int,input().split())
           12 12 14
           
SyntaxError: '(' was never closed
x,y,z=list(map(int,input().split()))
           
12 13 114
x
           
12
y
           
13
z
           
114
email,password = input().split()
           
charani@gmail.com 1234
email
           
'charani@gmail.com'
password
           
'1234'
pro1,pro2,pro3 = list(map(float,input().split()))
           
12.3 45.5 65.5
pro1
           
12.3
pro2
           
45.5
pro3
           
65.5
#output formatting:
           
a=10
           
b=10.3
           
c="codegnan"
           
a
           
10
b
           
10.3
c
           
'codegnan'
print(a,b,c)
           
10 10.3 codegnan
print(a,b,c,sep='')
           
1010.3codegnan
print(a,b,c,sep=@)
           
SyntaxError: invalid syntax
print(a,b,c,sep='@')
           
10@10.3@codegnan
print(a,b,c,end='\n\n')
           
10 10.3 codegnan

print(a,b,c,end='@')
           
10 10.3 codegnan@
print("a=",a,"b=",b,"c=",c)
           
a= 10 b= 10.3 c= codegnan
print(f'a={a} b={b} c={c})
      
SyntaxError: unterminated f-string literal (detected at line 1)
print(f'a={a} b={b} c={c}')
      
a=10 b=10.3 c=codegnan
print(f'a value is {a}')
      
a value is 10
print('a=%d b=%f c=%s' %(a,b,c))
      
a=10 b=10.300000 c=codegnan
print('a={} b={} c={}' .format(a,b,c))
      
a=10 b=10.3 c=codegnan
print('a={} b={} c={}' .format(b,a,c))
      
a=10.3 b=10 c=codegnan
print('a={0} b={1} c={2}' .format(a,b,c))
      
a=10 b=10.3 c=codegnan
print('a={1} b={2} c={0}' .format(a,b,c))
      
a=10.3 b=codegnan c=10
#string= collection of values are characters and they are enclosod with quotations
      
#immutable:we can modify/change  within its object referal-ordered property
      
#operation on string concadination(+) hastrick(*)
      
c="python"
      
c
      
'python'
c="py"
      
c
      
'py'
c=c+"on"
      
c
      
'pyon'
id(c)
      
1306878188048
c="python"
      
id(c)
      
1306832791872
l=[1,2,3]
      
1.appened(4)
      
SyntaxError: invalid decimal literal
1.append(4)
      
SyntaxError: invalid decimal literal
1.appened(4)
      
SyntaxError: invalid decimal literal
id(l)
      
1306878248064
a="hello"
      
b="world"
      
a+b
      
'helloworld'
a*2
      
'hellohello'
a*10
      
'hellohellohellohellohellohellohellohellohellohello'
"*"*20
      
'********************'
a
      
'hello'
'0' in a
      
False
'z' not in a
      
True
#indexing and slicing   index means  accessing a particular value we have positive(starts 0) and negative indexing(start with -1)
      
#slicing is accessing for group of values are multiple values
      
>>> c="python"
...       
>>> c[0]
...       
'p'
>>> c[1]
...       
'y'
>>> c[5]
...       
'n'
>>> c[-1]
...       
'n'
>>> c[-4]
...       
't'
>>> KeyboardInterrupt
>>> #[start:stop+1:step]=>[0:n:1]
...       
>>> c[0:6]
...       
'python'
>>> c[:6]
...       
'python'
>>> c[7:11]
...       
''
>>> c
...       
'python'
>>> c="python java c c++"
...       
>>> c
...       
'python java c c++'
>>> c[::2]
...       
'pto aacc+'
c[12:]
      
'c c++'
c[::-1]
      
'++c c avaj nohtyp'
c[-1:-4:-1]
      
'++c'
