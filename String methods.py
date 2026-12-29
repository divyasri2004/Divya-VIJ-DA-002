Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#String methods
a="Divya"
len(a)
5
b="python"
len(b)
6
c=""
len(c)
0
d=" "
len(d)
1
e="I am divya from cherukupalli"
len(e)
28
#Count
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("t")
5
a.count("w")
2
a.count("k")
2
a.count("l')
        
SyntaxError: unterminated string literal (detected at line 1)
a.count("l")
        
4
a.count(" ")
        
3
#Find()
        
a="python"
        
a.find("y")
        
1
a.find("o")
        
4
a.find("a")
        
-1
b="hello"
        
b.find("l")
        
2

#escape sequence
        
#\n->new line
        
#\t->tab space
        
a="name\nmobileno\tmailid\naddress"
        
print(a)
        
name
mobileno	mailid
address
a="name:divya\nmobileno:8919586215\tmailid:divyasrithadikamalla2004@gmail.com\naddress:cherukupalli"
        
print(a)
        
name:divya
mobileno:8919586215	mailid:divyasrithadikamalla2004@gmail.com
address:cherukupalli
#replace
        
a=
        
SyntaxError: invalid syntax
a="work untill you succeed"
        
a.replace("work","wait")
        
'wait untill you succeed'
b=a.replace("work","wait")
        
b
        
'wait untill you succeed'
#upper
        
a="divya"
        
a.upper()
        
'DIVYA'
a.lower()
        
'divya'
b="python"
        
b.capttilize()
        
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    b.capttilize()
AttributeError: 'str' object has no attribute 'capttilize'. Did you mean: 'capitalize'?
b.capitalize()
        
'Python'
b.title()
        
'Python'
c="i am divya"
        
c.title()
        
'I Am Divya'
c.capitalize()
        
'I am divya'
#conditions
        
a="data"
        
a.isupper()
        
False
a.islower()
        
True
a.isdisti()
        
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    a.isdisti()
AttributeError: 'str' object has no attribute 'isdisti'
a.isdigit()
        
False
a.isalpha()
        
True
a=123
        
a.isalpha()
        
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    a.isalpha()
AttributeError: 'int' object has no attribute 'isalpha'
a.isdigit()
        
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    a.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
b="12345"
        
b.digit()
        
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    b.digit()
AttributeError: 'str' object has no attribute 'digit'. Did you mean: 'isdigit'?
b.isdigit()
        
True
d="pythoncourse"
        
d.isalpha()
        
True
a="hello"
        
a.isalnum()
        
True
a="divya123"
        
a.isalnum()
        
True
c="divya@123"
        
c.isalnum()
        
False
d="divya t"
        
d.isalnum()
        
False
f="8919"
        
f.isdigit()
        
True
g="python"
        
a.startswith("p")
        
False
a.startswith("p")
        
False
g.startswith("p")
        
True
g.endswith("n")
        
True
g.startswith("a")
        
False
#strip
        
#lstrip,rstrip
        
a="             divya"
        
a.strip()
        
'divya'
a.rstrip()
        
'             divya'
a.lstrip()
        
'divya'
>>> #split()
...         
>>> a="i am divya sri from cherukupalli"
...         
>>> a.split()
...         
['i', 'am', 'divya', 'sri', 'from', 'cherukupalli']
>>> d="i am learning data alaytics at codegnan vijayawada"
...         
>>> d.split()
...         
['i', 'am', 'learning', 'data', 'alaytics', 'at', 'codegnan', 'vijayawada']
>>> #Join
...         
>>> a="vij","hyb","vzg"
...         
>>> "".join()
...         
Traceback (most recent call last):
  File "<pyshell#96>", line 1, in <module>
    "".join()
TypeError: str.join() takes exactly one argument (0 given)
>>> "".join(a)
...         
'vijhybvzg'
>>> " ".join(a)
...         
'vij hyb vzg'
>>> b="divya"
...         
>>> "p".join(b)
...         
'dpipvpypa'
>>> d="divya","sri"
...         
>>> "p".join(d)
...         
'divyapsri'
>>> f="divya","sri"
...         
>>> "p".title.join(f)
...         
Traceback (most recent call last):
  File "<pyshell#104>", line 1, in <module>
    "p".title.join(f)
AttributeError: 'builtin_function_or_method' object has no attribute 'join'
