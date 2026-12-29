Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#concatenation
#string methods
a="code"
b="gnan"
print(a+b)
codegnan
a="data"
b="analytisc"
print(a+b)
dataanalytisc
fname="divya"
lname="sri"
print(fname+lname)
divyasri
print(fname+""+lname)
divyasri
print(fname+" "+lname)
divya sri
print((fname+" "+lname).title())
Divya Sri
print(fname.title()+lname.title())
DivyaSri
print(fname.title()+" "+lname.title())
Divya Sri
#formating
a=10
b=4
print(a+b)
14
print("the sum of",a+b)
the sum of 14
name="divya"
print("name is",name)
name is divya
age=22
>>> print("your age is",age)
your age is 22
>>> #format
>>> a="divya"
>>> b="sri"
>>> print("hello",a+b)
hello divyasri
>>> print("hello {}{}".format(a,b))
hello divyasri
>>> print("hello {} {}".format(a,b))
hello divya sri
>>> print("hello {} hello {}".format(a,b))
hello divya hello sri
>>> print("hello {} \nhello {}".format(a,b))
hello divya 
hello sri
>>> print("hello {} \thello {}".format(a,b))
hello divya 	hello sri
>>> print("hello {} \nhello {}".format(a,b)).title())
SyntaxError: unmatched ')'
>>> print(("hello {} \nhello {}".format(a,b)).title())
Hello Divya 
Hello Sri
>>> #string
>>> a="divya"
>>> b="sri
SyntaxError: unterminated string literal (detected at line 1)
>>> "
SyntaxError: unterminated string literal (detected at line 1)
>>> a="divya"
>>> b="sri"
>>> print(f"hello {a}{b}")
hello divyasri
>>> print(f"hello {a} {b}")
hello divya sri
>>> print(f"hello {a} hello {b}")
hello divya hello sri
>>> print((f"hello {a} \nhello {b}").title())
Hello Divya 
Hello Sri
>>> print((f"hello {a} \thello{b}").title())
Hello Divya 	Hellosri
>>> print(f"hello {a} \thello {b}").title())
SyntaxError: unmatched ')'
>>> print((f"hello {a} \thello {b}").title())
Hello Divya 	Hello Sri
