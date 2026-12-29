Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a={2,4.5,"python",2+4j,True,False}
print(a)
{False, True, 2, 4.5, 'python', (2+4j)}
type(a)
<class 'set'>
b={6,9,3,6,9,2,1,10}
print(b)
{1, 2, 3, 6, 9, 10}
#add
a={10,30,90}
a.add(100)
a
{10, 100, 90, 30}
#subset
a={1,2,3,4,5,6,7,8}
b={5,6,7,8}
a.issubset(b)
False
b.issubset(a)
True
#superset
a={1,2,3,4,6,7,8,9}
b={6,7,8,9}
a.issuperset(b)
True
b.issuperset(a)
False
c={divya,geetha,kamala,kumari}
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    c={divya,geetha,kamala,kumari}
NameError: name 'divya' is not defined
d={black,blue,green,red}
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    d={black,blue,green,red}
NameError: name 'black' is not defined
c={"divya","geetha","kamala"}
d={"divya"."kamala"}
SyntaxError: invalid syntax
c.issubset(d)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    c.issubset(d)
NameError: name 'd' is not defined. Did you mean: 'id'?
#union
a={10,11,12,13,14,15}
b{14,15,16,17,18}
SyntaxError: invalid syntax
b={14,15,16,17,18}
a.union(b)
{10, 11, 12, 13, 14, 15, 16, 17, 18}
#intersection
a={20,30,40,50}
b={30,20}
a.intersection(b)
{20, 30}
b.intersection(a)
{20, 30}
a={"divya","sri","kamala"}
b={"divya","kamala"}
a.intersection(b)
{'divya', 'kamala'}
b.intersection(a)
{'divya', 'kamala'}
#diffrecne
a={2,3,4,5,6,7}
b={2,3,5,10,20}
a.difference(b)
{4, 6, 7}
b.diffrence(a)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    b.diffrence(a)
AttributeError: 'set' object has no attribute 'diffrence'. Did you mean: 'difference'?
b.difference(a)
{10, 20}
#update
a={2,3,4,5,6,7}
b={5,6,7,8,9,10,11,12}
a.update(b)
a
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}
b.update(a)
b
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}
a
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}
b
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}
#symmetric diffrence
#symmetric is the same values is delete the list
a={2,3,4,5,6,7,8}
b={2,3,5,10,20,30,40}
a.symmetric_difference(b)
{4, 6, 7, 40, 8, 10, 20, 30}
b.symmetric_difference(a)
{4, 6, 7, 8, 40, 10, 20, 30}
#diffrence update
a={2,3,4,5,6,7}
b={2,3,4,6,7,8}
a.difference_update(b)
a
{5}
b.difference_update(a)
b
{2, 3, 4, 6, 7, 8}
#intersection update
#intersection is the same values
a={2,3,4,5,6,7}
b={4,6,5}
a.intersection_update(b)

a
{4, 5, 6}
b.intersection_update(a)
b
{4, 5, 6}
#symmetric diffrence update
a={1,4,5,2,5,6,7,8}
b={7,8,9,10,11}
a.symmetric_difference_update(b)
a
{1, 2, 4, 5, 6, 9, 10, 11}
b.symmetric_difference_update(a)
a
{1, 2, 4, 5, 6, 9, 10, 11}
#copy
a={1,2,3,4,5,6}
a.copy()
{1, 2, 3, 4, 5, 6}
#pop
a={1,2,3,4,5,6,7,8}
>>> a.pop()
1
>>> #remove
>>> a=1
>>> a={1,2,3,4,5,6,7}
>>> a.remove(7)
>>> a
{1, 2, 3, 4, 5, 6}
>>> a.remove(1)
>>> a
{2, 3, 4, 5, 6}
>>> #discard
>>> a={2,3,4,6,7}
>>> a.discard(6)
>>> a
{2, 3, 4, 7}
>>> a.clear()
>>> a
set()
>>> b=set()
>>> a.add(10000)
>>> a
{10000}
>>> b=set()
>>> a.add(100,80,70)
Traceback (most recent call last):
  File "<pyshell#106>", line 1, in <module>
    a.add(100,80,70)
TypeError: set.add() takes exactly one argument (3 given)
>>> #isdisjoin
>>> #isdisjoin is the both diffrest numbers of sets
>>> a={1,3,2,4,5,6}
>>> b={10,11,12,13,14,15,16}
>>> a.isdisjoint(b)
True
>>> c={1,2,3,4,5}
>>> d={61,2,6,7,8}
>>> c.isdisjoint(d)
False
>>> d.isdisjoint(c)
False
>>> #len
>>> #list lo index and count ane vi undavu because  list is a no repeated values
>>> a={1,2,3,4,5,6}
>>> len(a)
6
