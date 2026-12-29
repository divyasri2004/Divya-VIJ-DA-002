Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list topis
#how to create a list
a=[7,4.555,"python",3+4j,True,False]
print(a)
[7, 4.555, 'python', (3+4j), True, False]
type(a)
<class 'list'>
b=5.00
type(b)
<class 'float'>
c=[5.100]
type(c)
<class 'list'>
#append(0
#APPEND()
a=["python","java","c++","c"]
a.append(["css","js"])
a
['python', 'java', 'c++', 'c', ['css', 'js']]
a.append("html")
a
['python', 'java', 'c++', 'c', ['css', 'js'], 'html']
#EXTEND()
a=["vijayawada","cherukupalli"]
a.extend(["vzg","bag"])
a
['vijayawada', 'cherukupalli', 'vzg', 'bag']
b=["i","am","data","analtices"]
b.extend(["traineer"])
b
['i', 'am', 'data', 'analtices', 'traineer']
#INSERT()
a=["apple","banana"]
a.insert(1,grapes")
         
SyntaxError: unterminated string literal (detected at line 1)
a.insert(1,"grapes")
         
a
         
['apple', 'grapes', 'banana']
#INDEX()
         
a=["c","c++","java","python"]
         
a.index()
         
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    a.index()
TypeError: index expected at least 1 argument, got 0
a.index("java")
         
2
a.index("python")
         
3
a.index("c")s
         
0
#SORT()
         
a=["black","blue","green"]
         
a.sort()
         
a
         
['black', 'blue', 'green']
b=["apple","grapes","black"]
         
a.sort()
         
b.sort()
         
b
         
['apple', 'black', 'grapes']
#REMOVE()
         
a=["python","code"]
         
a.remove("code")
         
a
         
['python']
a.remove("python")
         
a
         
[]
#POP()
         
a=["code","codegnan","python","trainer"]
         
a.pop(1)
         
'codegnan'
a.pop(0)
         
'code'
a.pop(3)
         
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    a.pop(3)
IndexError: pop index out of range
a.pop(2)
         
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    a.pop(2)
IndexError: pop index out of range
a.pop()
         
'trainer'
#COPY()
         
a=["hi","divya","how","are","you"]
         
a.copy()
         
['hi', 'divya', 'how', 'are', 'you']
b=a.copy()
         
b
         
['hi', 'divya', 'how', 'are', 'you']
b=a
         
b
         
['hi', 'divya', 'how', 'are', 'you']
#CLEAR()
         
a=["hi","divya"]
         
a.clear()
         
a
         
[]
a.append("divya")
         
a
         
['divya']
c.ectand(["data","in","python"])
         
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    c.ectand(["data","in","python"])
AttributeError: 'list' object has no attribute 'ectand'. Did you mean: 'extend'?
c.extend(["data","in","python"])
         
c
         
[5.1, 'data', 'in', 'python']
#LEN()
         
a=["divya","geetha","sri"]
         
len(a)
         
3
b="divya"
         
len(b)
         
5
c=["divya"]
         
len(c)
         
1
#TUPLE()
         
a=(4,5.77,"python",4+2j,True,False)
         
print(a)
         
(4, 5.77, 'python', (4+2j), True, False)
type(a)
         
<class 'tuple'>
len(a)
         
6
#COUNT()
         
a=["divya","sri","divya","geetha"]
         
a.count("divya")
#TASK
a=[9,1,5,2,8,4,6,3,7,0]
#then output is[7,6,4,3,0,9,8,5,2,1
         
#then output is[7,6,4,3,0,9,8,5,2,1]
         
a1=a[0:5]
         
>>> a1
...          
[9, 1, 5, 2, 8]
>>> a2=a[5:10]
...          
>>> a2
...          
[4, 6, 3, 7, 0]
>>> a1.sort()
...          
>>> a1
...          
[1, 2, 5, 8, 9]
>>> a2.sort()
...          
>>> a2
...          
[0, 3, 4, 6, 7]
>>> a1.reverse
...          
<built-in method reverse of list object at 0x000001C4914F0700>
>>> 

... 
... 
>>> 
>>> a1.reverse()
...          
>>> a1
...          
[9, 8, 5, 2, 1]
>>> a2.reverse()
...          
>>> a2
...          
[7, 6, 4, 3, 0]
>>> c=a1+a2
...          
>>> c
...          
[9, 8, 5, 2, 1, 7, 6, 4, 3, 0]
>>> c=a2+a1
...          
>>> c
...          
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
