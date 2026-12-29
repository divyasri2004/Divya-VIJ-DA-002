Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
#logical operator using and,or,not
a=10
b=20
print(a<b and b<a)
False
print(a>b and b>a)
False
print(a>b and b<a)
False
print(a>b and b>a)
False
print(a<b and b>a)
True
print(a<b or b>a)
True
print(a>b not b<a)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print(a<b not b>a)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
#membership operator
a=10
b=[10,40,60,80,100]
print(a in 30)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    print(a in 30)
TypeError: argument of type 'int' is not a container or iterable
print(20 in a)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    print(20 in a)
TypeError: argument of type 'int' is not a container or iterable
print(20 in b)
False
print(10 in b)
True
print(90 in b)
False
print(60 in b)
True
#their membership operator using in,in not
#identify operator
#using of is , is not
a=10
b=5
print a is int
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
print(a is int)
False
print(a is not int)
True
a=10



a="10"
b="2.999"
c="divya"
d=4+9j
e=True or False
print(a is int)
False
print(a is not int)
True
print(b is int)
False
print9b is not int)
SyntaxError: unmatched ')'
print(b is not int)
True
print(c is int)
False
print(e is not int)
True
print(e is int)
False
print(e is not int)
True




#string methods
a="divvya"
print(a.uuper())
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    print(a.uuper())
AttributeError: 'str' object has no attribute 'uuper'. Did you mean: 'upper'?
print(a.upper())
DIVVYA
print(a.lower())
divvya
print(a.capitalize())
Divvya
print(a.tittle())
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    print(a.tittle())
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
print(a.title())
Divvya
print(a.swapcase())
DIVVYA

#searching methoda
a="divya sri from cherukupalli"
print(a.find("i"))
1
print(a.find("ll"))
24
z="divya sri from cherukupalli"
print(z.find("ll"))
24
print(z.find("d"))
0
print(z.find("f"))
10
#count
a="divya sri"
print(a.count())
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    print(a.count())
TypeError: count expected at least 1 argument, got 0
print(a.count("i"))
2
print(a.count("a"))
1
#startwith
a="cherukupalli"
print(a.startwith("c"))
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    print(a.startwith("c"))
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
print(a.startswith())
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    print(a.startswith())
TypeError: startswith expected at least 1 argument, got 0
print(a.startswith("ch"))
True
print(a.endswith("lli"))
True
print(a.count("l"))
2
#strip
a="divya"
print(a.strip())
divya
print(a.rstrip())
divya
print(a.lstrip())
divya
a="divya sri from vij"
print(a.strip())
divya sri from vij
print(a.marge())
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    print(a.marge())
AttributeError: 'str' object has no attribute 'marge'
print(a.rstrip())
divya sri from vij
print(a.lstrip())
divya sri from vij
print(a.\nlstrip())
SyntaxError: unexpected character after line continuation character


#replace&split
a="python cource in codegnan"
print(a.replace("python","data analytics")


print(a.replace("python","DA")
      
SyntaxError: '(' was never closed
print(a.replace("python","DA"))
      
DA cource in codegnan
print(a.replace("cource",vijayawada"))
                
SyntaxError: unterminated string literal (detected at line 1)
print(a.replace("cource","vijayawada"))
                
python vijayawada in codegnan


print(a.split())
                
['python', 'cource', 'in', 'codegnan']
a="divyasritadikamalla"
                
print(a.split())
                
['divyasritadikamalla']
b="divya sri tadikamalla"
                
print(b.split())
                
['divya', 'sri', 'tadikamalla']
print(a.join())
                
Traceback (most recent call last):
  File "<pyshell#111>", line 1, in <module>
    print(a.join())
TypeError: str.join() takes exactly one argument (0 given)


#join
                
a="divya"
                
print(a.join("sri"))
                
sdivyardivyai
b="divya"
                
>>> print(a.join("t"))
...                 
t
>>> print(b.join("t"))
...                 
t
>>> #isalpha
...                 
>>> a="divya"
...                 
>>> print(a.isalpha())
...                 
True
>>> b="1234"
...                 
>>> print(b.isdigit())
...                 
True
>>> c="divya 426"
...                 
>>> print(c.isalnum())
...                 
False
>>> d="divya426"
...                 
>>> print(d.isalnum())
...                 
True
>>> f="divya"
...                 
>>> print(f.isupper())
...                 
False
>>> print(f.islower())
...                 
True
>>> print(f.isspace())
...                 
False
