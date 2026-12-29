Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
#arthematic
a=20
b=10
print(a+b)
30
print(a-b)
10
print(a*b)
200
print(a//b)
2
print(a/b)
2.0
print(a**b)
10240000000000
print(a%b)
0
#assignment
a=3
b=5
a+=2
a
5
a=2
b=3
a+=b
a
5
a-=2
a-=b
a
0
a*=2
a
0
a*=3
a
0
a//=2
a
0
a/=3
a
0.0
a%=2
a
0.0
a+=2
b+=2
b
5
b-=3
b
2
b*=2
b
4
b//=2
b
2
b/=3
b
0.6666666666666666
b%=2
b
0.6666666666666666
#comparision operator
a=10
b=15
a<b
True
a>b
False
b<a
False
b>a
True
a!=b
True
b!=a
True
a<=b
True
a>=b
False
b<=a
False
b>=a
True
a==b
False
b==a
False
#logical operator
a=3
b=5
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b>a
True
a<=b or b>=a
True
a!=b or a==b
True
not true
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
a<b not b>a
SyntaxError: invalid syntax
not true
Traceback (most recent call last):
  File "<pyshell#73>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
a<b not b>a
SyntaxError: invalid syntax
not true
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
not True
False
not False
True
#identify operator
a=10
type(a) is int
True
type(a) is not float
True
>>> type(a) is float
False
>>> type(a) is not int
False
>>> type(a) is str
False
>>> type(a) is not str
True
>>> type(a) is complex
False
>>> type(a) is not complex
True
>>> type(a) is bool
False
>>> type(a) is not bool
True
>>> #membership operator
>>> d=10,20,30,40,50
>>> 10 in a
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    10 in a
TypeError: argument of type 'int' is not a container or iterable
>>> 10 in d
True
>>> 50 in d
True
>>> 60 in d
False
>>> 60 not d
SyntaxError: invalid syntax
>>> 60 not in d
True
>>> #bitwise operator
>>> a=5
>>> b=2
>>> a&b
0
>>> a|b
7
>>> a~b
SyntaxError: invalid syntax
>>> a=6
>>> ~a
-7
