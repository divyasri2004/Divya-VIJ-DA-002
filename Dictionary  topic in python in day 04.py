Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dictionary
#create a dictionary
a={"name":"divya","age":22}
print(a)
{'name': 'divya', 'age': 22}
len(a)
2
type(a)
<class 'dict'>
#access a value
a={"name":"divya","age":22}
print(a["name"])
divya
#access a key
a={"name":"divya","age":22}
print(a["divya"])
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    print(a["divya"])
KeyError: 'divya'
a.keys("divya")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.keys("divya")
TypeError: dict.keys() takes no arguments (1 given)
a.keys()
dict_keys(['name', 'age'])
#get()
a={"name":"divya","age":22}
a.get("name")
'divya'
a.itema()
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    a.itema()
AttributeError: 'dict' object has no attribute 'itema'. Did you mean: 'items'?
a.items()
dict_items([('name', 'divya'), ('age', 22)])
#update()
a={"name":"divya","age":22}
a.update({"age":23})
a
{'name': 'divya', 'age': 23}
#pop()
a={"name":"divya","age":22}
a.pop("age")
22
#popitem()
a={"name":"divya","age":22}
a.pop()
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
>>> a.pop("age")
22
>>> a.popitem("divya")
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    a.popitem("divya")
TypeError: dict.popitem() takes no arguments (1 given)
>>> a.popitem()
('name', 'divya')
>>> a
{}
>>> #clear()
>>> a={"name":"divya","age":22}
>>> a.clear()
>>> a
{}
>>> #copy()
>>> a={"name":"divya","age":22}
>>> a.copy()
{'name': 'divya', 'age': 22}
>>> #setefault()
>>> a={"name":"divya","age":22}
>>> a.setdefault("age",22)
22
>>> #fromkeys
>>> KeyboardInterrupt
>>> a={"name":"divya","age":22}
>>> b=dic.fromkeys(a,0)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    b=dic.fromkeys(a,0)
NameError: name 'dic' is not defined. Did you mean: 'dir'?
>>> a.fromkeys(["food":"biryani"])
SyntaxError: invalid syntax
>>> a.fromkeys(["biryani"])
{'biryani': None}
