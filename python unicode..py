Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> x=[1,2,3]
>>> id(x[0])
140717431092344
>>> id(x[1])
140717431092376
>>> asiic("a")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    asiic("a")
NameError: name 'asiic' is not defined. Did you mean: 'ascii'?
>>> ascii("A")
"'A'"
>>> ord("A")
65
>>> chr(65)
'A'
