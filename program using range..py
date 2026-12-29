#2nd table:
'''n=int(input())
for i in range(1,11):
    print(n,i,n*i)
    print(f"{n}*{i}={n*i}")'''

#2nd table ni reverse lo print cheyatum:
'''n=int(input())
for i in range(1,51):
    print(n,i,n*i)'''

'''n=int(input())
upto=int(input())
for i in range(1,upto+1):
    print(n,i,n*i)
    print(f"{n}*{i}={n*i}")
    if i%10==0:
        print()'''

#Capital letters:
'''for i in range(65,91):
    print(chr(i),end=", ")'''

#small letters:
'''for i in range(97,123):
    print(chr(i),end=",")'''
#SMALL LETTERS reverse order:
'''for i in range(122,96 ,-1):
    print(chr(i),end=" ")'''
#capital letters in reverse order:
'''for i in range(90,64,-1):
    print(chr(i),end=" ")'''
#by using for loop.
'''start=65
while start<91:
    print(chr(start),end=" ")
    start+=1'''
#reverse order:
'''start=90
while start>=65:
    print(chr(start),end=" ")
    start-=1'''
#To print the only capital letters.
'''str="DeVeloPErS"
a=[]
a.append("DVPE")
print(a)'''

#To print the only capital letters in by using upper().
'''str="DeVeloPErS"
for i in str:
    if i.isupper():
        print(i,end=" ")'''
#To print the only smaller letters by using the islower().
'''str="DeVeloPErS"
for i in str:
    if i.islower():
        print(i,end=" ")'''

#capital letter small,small letter capital:
#Not using swapcase.
'''str="DeVeloPErS"
for i in str:
    if i.swapcase():
        print(i,end=" ")'''

'''str="DeVeloPErS"
for i in str:
    if i.islower():
        print(i.upper(),end=" ")
    else:
        print(i.lower(),end=" ")'''

#usig while loop:
'''str="DeVeloPErS"
i=0
while i < len(str):
    if  s[i].islower():
        print(str[i].upper(),end=" ")
    else:
        print(str[i].lower(),end=" ")
    i+=1 '''

#reverse order:
'''word="coder"
start=len(word)-1
while start>=0:
    print(word[start],end="")
    start-=1'''
#palindrome or not:
'''w="madam"
temp=w
rev=[]
i=len(temp)-1
while i >-1:
    rev.append(temp[i])
    i-=1
print(rev)'''

'''w="most"
temp=w
rev=[]
i=len(temp)-1
while i >-1:
    rev.append(temp[i])
    i-=1
print(rev,w)
print("".join(rev))'''
##Quation is it is palidrome or not palidrome:
#Not palidrome:
'''w="most"
temp=w
rev=[]
i=len(temp)-1
while i >-1:
    rev.append(temp[i])
    i-=1
final="".join(rev)
if final==w:
    print("palidrome")
else:
    print("Not palidrome")'''
#Palidrome:
'''w="madam"
temp=w
rev=[]
i=len(temp)-1
while i >-1:
    rev.append(temp[i])
    i-=1
final="".join(rev)
if final==w:
    print("palidrome")
else:
    print("Not palidrome")'''
#USING FOR LOOP:
#TASK 1:
#V0WLES:
'''word="codegnan"
vowels=""
consonants=""
for i in word:
    if i in "aeiouAEIOU":
        vowels=vowels+i
    else:
        consonants=consonants+i
print("vowels:",vowels)
print("consonants:",consonants)'''

#2):only sum the even numbers:
'''num=[10,20,30,40,50,60]
total=0
for i in num:
    if i %2==0:
        total=total+i
print("sum of all even num:",total)'''

#3):even index and odd values:
'''a=[10,20,30,40,50,60]
for i in range(0,len(a),2):
    if a[i] %2!=0:
        print(a[i])'''

#4):odd index even values:
'''num=[10,20,30,40,50,60]
for i in range(1,len(num),2):
    if num[i] % 2==0:
        print(num[i])'''

#5):any string to give:
'''s="divya123"
letters=0
numbers=0
for i in s:
    if i.isalpha():
        letters=letters+1
    elif i.isdigit():
        numbers=numbers+1
print("letters:",letters)
print("numbers:",numbers)'''

#USING WHILE LOOP:
#VOWLES:
'''word="codegnan"
i=0
while i <len(word):
    if word[i] in "aeiouAEIOU":
       print(word[i],"vowels")
    else:
        print(word[i],"consonants")
    i=i+1'''
#EVEN NUMBER WITHOUT USING SUM:
'''a=[10,20,30,40,50,60]
i=0
total=0
while i<len(a):
    if a[i] %2==0:
        total=total+a[i]
    i=i+1
print(total)'''

#even index and odd values:
'''a=[10,20,30,40,50,60]
i=0
while i<len(a):
    if a[i] %2 !=0:
        print(a[i])
    i=i+2'''    #em values print avvavu becuse the total values is even so emty output.

#odd index and even values:
'''a=[10,20,30,40,50,60]
i=1
while i<len(a):
    if a[i] %2==0:
        print(a[i])
    i=i+2'''

#count numbers and count the letters:
'''s="divyasri1234"
numbers=0
letters=0
i=0
while i<len(s):
    if s[i].isalpha():
        letters=letters+1
    elif s[i].isdigit():
        numbers=numbers+1
    i=i+1
print("letters:",letters)
print("numbers:",numbers)'''

#my own coading:
#any string to give:
'''s="divyasri1234"
letters=0
numbers=0
if i in s:
    if i.ialpha():
        lettrers=letters+1
    elif i.isdigit():
        numbers=numbers+1
print("letters:",letters)
print("numbers:",numbers)'''

#vowels:
'''a="codegnan"
vowles=""
consonants=""
for i in a:
    if i in "aeiouAEIOU":
        vowles=vowles+1
    else:
        consonants=consonants+1
print("vowles:",vowles)
print("consonants:",consonants)'''

#29/12/2026:MONDAY
#collection of data is map.
'''n=list(map(int,input().split()))
print(n)'''
#with colum tho.
'''n=list(map(int,input().split(";")))
print(n)'''
#ingerinput:
'''s=list(input().split())
print(s)'''

'''n=tuple(input().split())
print(n)'''

#string input:
'''n=set(input().split())
print(n)'''

#anothe method that is eval method:
'''n=eval(input())
print(n)'''#dic lo kuda cheyachu(homogenise and hetrogenious).

'''n=3
d={}
for i in range(n):
    nmae=input()
    marks=int(input())
    d[name]=marks
print(d)'''

'''n=3
d={}
for i in range(n):
    print(f"your are sending {i+1}record:")
    name=input("enter name:")
    marks=int(input("enter marks:" ))
    d[name]=marks
print(d)'''

'''d={'john':2345,'sai':3456,'balayya':654}
for i in d:
    print(i)'''

'''d={'john':2345,'sai':3456,'balayya':654}
for i in d:
    print(d[i])'''
#keys and values.
'''d={'john':2345,'sai':3456,'balayya':654}
for i in d:
    print(i,d[i])'''

'''d={'john':2345,'rohan':3456,'balayya':654}
for i in d:
    if i.endswith("n"):
        print(i)'''
#TASK:
'''d={'john':2345,'rohan':3456,'balayya':654}
for i in d:
    if i.endswith("n"):
        print(i)
for key,values in d.items():
    print(keys,values)'''
#
'''d={'john':2345,'rohan':3456,'balayya':654}
for i in d:
    if i.endswith("n"):
        print(i)
for key,values in d.items():
    if len(key)>4:
        print(key)'''
#TASK:



    
    
    
        


    
    
    








    
 

        






        
    
    
