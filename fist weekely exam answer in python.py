Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#exam paper:
#1)AS
a=[ram,priya,anil]
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a=[ram,priya,anil]
NameError: name 'ram' is not defined
a=["ram","priya","anil"]
a.sort()
a
['anil', 'priya', 'ram']
#2)AS
a=["hello python"]
a="hello python"
b=a.strip()
print(b)
hello python
#3)as;
a=[5,10,15,20]
print("first element:",a[0])
first element: 5
print("last element:",a[3])
last element: 20
#3)AS;
#4)AS;
a=int(input("enter a number:"))
enter a number:25
if a%==0
SyntaxError: invalid syntax
if a %5==0
SyntaxError: expected ':'
if a%5==0:
    print("divisible by 5")
    else:
        
SyntaxError: invalid syntax
#4)AS:
a=int(input("Enter a number:"))
Enter a number:25
if a%5==0:
    print("divisible by 5")
    print("not divisible by 5")

    
divisible by 5
not divisible by 5
      (or)
      
SyntaxError: unexpected indent
a=25
b=5
c=a//b
print(c)
5
#5)AS:
a=[10,20,30]
len(a)
3
b=[1,2,3,4,5]
len(b)
5
c=[]
len(c)
0
#6)AS;
a=[1,2,2,3,2]
a.count(2)
3
#6)AS;
a=[1,2]
b=[3,4]
c=a+b
print(c)
[1, 2, 3, 4]
#7)AS;
a="codegnan"
a[-7]+a[-6]+a[-5]+a[-4]+a[-3]
'odegn'
b="codegnan"
a[4:]
'gnan'
a[-7]+a[-6]+a[-5]+a[-4]+a[-3]
'odegn'
a[-1]+a[-2]+a[-3]+a[-4]+a[-5]
'nange'
a[-1]+a[-2]+a[-3]+a[-4]
'nang'
#9)AS:
b="codegnan"
b[-8]+a[-7]+a[-6]+a[-5]
'code'
#10)AS;
c="codegnan"
c[-6]+c[-5]+c[-4]+c[-3]
'degn'
c[-6]+c[-5]+c[-4]
'deg'
#11)AS;
a="codegnan"
a[-1]+a[-2]+a[-3]+a[-4]+a[-5]+a[-6]+a[-7]+a[-8]
'nangedoc'
#12)AS;
a="codegnan"
a[0]+a[2]+a[4]+a[6]
'cdga'
#13)AS;
a,b,c,d=10
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    a,b,c,d=10
TypeError: cannot unpack non-iterable int object
a=b=c=d=10
print(a,b,c,d)
10 10 10 10
#14)AS;
a=2
b=3
a,b=b,a
print(a,b)
3 2
#15)AS;
a="divya"
print(a)
divya
del(a)
a
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    a
NameError: name 'a' is not defined
#16)AS;
a=10
type(a)
<class 'int'>
#17)AS;
a=b=c=10=20=30
SyntaxError: cannot assign to literal
a,b,c=10,20,30
print(a,b,c)
10 20 30

print(a+b+c)
60
#18)As;
#tuple is create a lint that is called atuple
#use of tuple
a=[1,2,3,4]
type(a)
<class 'list'>
a=(2,4.55,"python",2+4j,True,False)
print(a)
(2, 4.55, 'python', (2+4j), True, False)
type(a)
<class 'tuple'>
#19)AS;
a=["python","divya","sri"]
a.append(["tadikamalla"])
a
['python', 'divya', 'sri', ['tadikamalla']]
a.remove(["python"])
Traceback (most recent call last):
  File "<pyshell#105>", line 1, in <module>
    a.remove(["python"])
ValueError: list.remove(x): x not in list
a.remove("python")
a
['divya', 'sri', ['tadikamalla']]
#20)AS;
a=int
a=inta=int(input("enter first number:"))
enter first number:10
b=int(input("enter second number:"))
enter second number:20
>>> c=int(input("enter third number:"))
enter third number:30
>>> avg=(a+b+c)/3
>>> print("average:",int(avg))
average: 20
>>> a=inta=int(input("enter first number:"))
enter first number:15
>>> a=inta=int(input("enter first number:"))
enter first number:25
>>> a=inta=int(input("enter first number:"))
enter first number:35
>>> c=(a+b+c)/3
>>> print("average:",int(avg))
average: 20
>>> b=inta=int(input("enter first number:"))
enter first number:15
>>> b=inta=int(input("enter first number:"))
enter first number:25
>>> b=inta=int(input("enter first number:"))
enter first number:35
>>> c=(b+b+b)/3
>>> print("average:",int(avg))
average: 20
>>> #24)AS;
>>> balance=1000
>>> deposit=int(input("enter deposit amount:"))
enter deposit amount:500
>>> balance=balance+deposit
>>> print("total balace:",balance)
total balace: 1500
>>> deposit=int(input("enter deposit amount:"))
... enter deposit amount:1000
... balance=balance+deposit
... print("total balace:",balance)
SyntaxError: multiple statements found while compiling a single statement
>>> deposit=int(input("enter deposit amount:"))
enter deposit amount:1000
>>> balance=balance+deposit
>>> print("total balace:",balance)
total balace: 2500
>>> balace=1000
>>> deposit=int(input("enter deposit amount:"))
enter deposit amount:1000
>>> balance=balance+deposit
>>> print("total balance:",balance)
total balance: 3500
