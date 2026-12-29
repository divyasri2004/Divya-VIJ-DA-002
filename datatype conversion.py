Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Datatype Conversion
int(5)
5
int(5.5)
5
int("divya")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("divya")
ValueError: invalid literal for int() with base 10: 'divya'
int(4+3j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(4+3j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
float(10)
10.0
float(7.9)
7.9
float("divya")
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    float("divya")
ValueError: could not convert string to float: 'divya'
float(4+3j)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    float(4+3j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
str(10)
'10'
str(5.5)
'5.5'
str("python")
'python'
str(4+2j)
'(4+2j)'
srt(True)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    srt(True)
NameError: name 'srt' is not defined. Did you mean: 'set'?
>>> srt(False)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    srt(False)
NameError: name 'srt' is not defined. Did you mean: 'set'?
>>> complex(10)
(10+0j)
>>> str(True)
'True'
>>> str(False)
'False'
>>> comples(5.5)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    comples(5.5)
NameError: name 'comples' is not defined. Did you mean: 'complex'?
>>> complex(5.5)
(5.5+0j)
>>> complex("python")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    complex("python")
ValueError: complex() arg is a malformed string
>>> complex(3+2j)
(3+2j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> bool(10)
True
>>> bool(4.5)
True
>>> bool("divya")
True
>>> bool(2+4j)
True
>>> boool(True)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    boool(True)
NameError: name 'boool' is not defined. Did you mean: 'bool'?
>>> bool(True)
True
>>> bool(False)
False
