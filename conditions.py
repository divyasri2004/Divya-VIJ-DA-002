 #conditions
#if conditions by using coparision operator
#<,>,<=,>=,==,!=.
'''a=4
b=8
if a<b:
    print("True")'''

'''a=4
b=8
if a>b:
    print("True")'''

'''a=4
b=8
if a<=b:
    print("match")'''

'''a=4
b=8
if a>=b:
    print("match")'''

'''a=9
b=10
if a!=b:
    print("not equal")'''

'''a=10
b=20
if a==b:
    print("equal")'''




#run time input:
'''a=int(input("Enter a value"))
b=int(input("Enter b value"))
if a<b:
    print("less")'''

'''a=int(input("Enter a value"))
b=int(input("Enter b value"))
if a>b:
    print("less")'''
'''a=int(input("enter a value"))
if a>40:
    print("gretaer")'''

'''a="python"
if a=="java":
    print("match")'''

'''a="python"
if a=="python":
    print("match")'''
#if conditions by using logical operators
'''a=5
b=10
if a<b and b<a:
    print("true")'''

'''a=7
b=11
if a<=b and b>a:
    print("true")'''

'''a=7
b=11
if a!=b and b==a:
    print("true")'''

'''a=10
b=20
if a<=b or b>=a:
    print("true")'''

'''a=8
b=12
if a<b and b>a:
    print("true")'''

'''a=6
b=9
if a<=b and b>=a:
    print("true")'''

'''a=8
b=12
if a!=b and a==b:
    print("true")'''

'''a=10
b=20
if not a<b:
    print("true")'''

'''a=10
b=20
if not a>b:
    print("true")'''

'''a=10
b=20
if not a<b and b>a:
    print("true")'''
#runtime input for logical.
'''a=int(input("enter a value"))
b=int(input("enter b value"))
if not a>b:
    print("true")'''
#if conditions by using identify operators
#is ,is not
'''a=5
if type(a) is int:
    print("it is int")'''

'''a=5
if type(a) is not  int:
    print("it is int")'''
#runtime input for identify operator:
'''a=int(input("enter the value"))
if type(a) is int:
    print("true")'''
'''a=float(input("enter the value"))
if type(a) is float:
    print("true")'''
#if-condition by using membership operator:
#in,not in
'''a=[1,2,3,4,5,6,7,8,9,10]
if 10 in a:
    print("true")'''

'''a=[1,2,3,4,5,6,7,8,9,10]
if 20 not in  a:
    print("true")'''

'''a=[1,2,3,4,5,6,7,8,9,10]
if 20 in a:
    print("true")'''
#runtime input for membership opetaror:
'''a=int(input("enter the value"))
if 30 in a:
    print(a)''' #error

'''a=[1,2,3,4,5,6,7,8,9,10]
b=int(input("value"))
if b in a:
    print("true")'''

#if-else condition by using by using comparision operator:
'''a=3
b=6
if a<b:
    print("less")
else:
    print("true")'''

'''a=3
b=6
if a>b:
    print("less")
else:
    print("true")'''
#logical operator:
'''a=3
b=6
if a<b and b>a:
    print("less")
else:
    print("true")'''

'''a=3
b=6
if a<b or b>a:
    print("less")
else:
    print("true")'''

'''a=10
b=20
if not a<b and b>a:
    print("less")
else:
    print("true")'''
#runtime input for logic operator:
'''a=int(input("enter the a value"))
b=int(input("enter the b value"))
if not a<b:
    print("true")
else:
    print("less")'''
#10/12/2026
#if-else condition by usig identify operator:
'''a=5
if type(a) is int:
    print("it is int")
else:
    print("it is not")'''
'''a=5
if type(a) is not int:
    print("it is int")
else:
    print("true")'''
#is-else condition by using membership operator:
'''a=[10,20,30,40,50,60,70]
if 10 in a:
    print("true")
else:
    print("not in a")'''
'''a=[10,20,30,40,50,60,70]
if 10 not in a:
    print("not")
else:
    print("true")'''

#task:
#1)Voting:
'''age=int(input("enter your age"))
if age>=18:
    print("eligible for voting")
else:
    print("not eligible for voting")'''
#2)Even or odd number:
'''num=int(input("enter a number"))
if num %2==0:
    print("even number")
else:
    print("odd number")'''
#3)Leap year:
'''year=int(input("enthr the year"))
if year%4==0:
    print("it is leap year")
else:
    print("not leap year")'''
#Vowels:
'''a=["a","e","i","o","u"]
letter=input("enter the letter").lower()
if letter in a:
    print("it is vowel")
else:
    print("it is consonant")'''
#11/12/2026:
#if-else meda task:
'''name=input("enter the name")
if name=="divya":
    print("welcom divya")
else:
    print("welcome gust")'''
#Task is multiple users:
'''names=["divya","sri","kamala","tejansh"]
a=input("enter the name")
if a in names:
    print("welcome",a)
else:
    print("welcome gust")'''


#11/12/2026
#if-else-if and multiple elif
'''a=8
b=10
if a>b:
    print("grater")
elif b>a:
    print("grater")
else:
    print("true")'''
'''a=7
b=11
if a<b:
    print("less")
elif b>a:
    print("grater")
elif a!=b:
    print("grater")
else:
    print("true")'''
#if-elif-else in logical ,identify,membership:
'''a=3
b=7
if a<b and b<a:
    print("no")
elif a>b or b<a:
    print("false")
elif not a<=b and a!=b:
    print("yes")
else:
    print("true")'''
#identify operator:
'''a=10
if type(a) is int:
    print("it is int")
elif  float:
    print("is is not int")
elif type(a) is not int:
    print("true")
else:
    print("true")'''
#membership operator:
'''a=[20,30,40,50]
if 10 in a:'''
#Task for cake:
'''cake=int(input("enter the price")
if cake==1200:
    print("redvelvet")
elif cake==1000:
    print("almound cake")
elif cake==1800:
    print("butterscth cake")
elif cake==2000:
    print("choclet cake"
else:
    print("cake is not avilable")'''
#Task pizza:
'''pizza=input("enter the pizza name")
if pizza=="BBQ":
    print(1000)
elif pizza=="crispy chicken pizza":
    print(800)
elif pizza=="panner pizza":
    print(600)
elif pizza=="corn":
    print(400)
elif pizza=="french frice&cake":
    print(200)
else:
    print("pizza is not avilable")'''
#In my own Task is marks:
#data is [>90 is A grade,>70 is B grade,>50 is C grade,fail:]
'''mark=int(input("enter the marks"))
if mark>=90:
    print("A")
elif mark>=70:
    print("B")
elif mark>=50:
    print("C")
else:
    print("Just pass")'''
##positive and negative and zero by usingg conditionsif-elif-else:
'''num=int(input("enter the num: "))S
if num>=0:
    print("psotive")
elif num<=0:
    print("negative")
else:
    prin("zero")'''
##Find the bigest number:gien data 25,40,15.
'''num=int(input("enter the num: "))
if num==25:
    print("small")
elif num==40:
    print("bigest")
else:
    print("smallest")'''
###find the biggest number:
'''a=25
b=40
c=15
if a>b and a>c:
    print("a is biggest")
elif b>a and b>c:
    print("b is biggest")
else:
    print("c is biggest")'''
##find the smallest number:
'''a=12
b=5
c=20
if a<b and a<c:
    print("a is smallest")
elif b<a and b<c:
    print("b is smallest")
else:
    print("c is smallest")'''
##Grade calculator:
'''mark=int(input("enter the num: "))
if mark>=90:
    print("A grade")
elif mark>=80:
    print("B grade")
elif mark>=70:
    print("C grade")
else:
    print("Fail")'''
##student result analysis:
'''name="Divya"
age=22
marks=78
attdence=85
if marks>=90:
    print("A grade")
elif marks>=75:
    print("B grade")
elif marks>=50:
    print("C grade")
else:
    print("fail")'''
#14/12/2026.
##multiple -if
'''a=5
b=10
if a<b:
    print("less")
if b>a:
    print("grater")
if a!=b:
    print("not equal")'''

'''a=8
b=11
if a>b:
    print("less")
if b>a:
    print("grater")
if a!=b:
    print("not equal")'''
#logical operator:
'''a=5
b=10
if a<b and b<a:
    print("true")
if not a>b:
    print("true")'''
#membership operator:
'''a=[10,20,30,40,50,60,70]
if 10 in a:
    print("true")
if 10 not in a:
    print("not")'''
#identify operator:
'''a=8
if type(a) is int:
    print("it is int")
if type(a) is not int:
    print("it is int")'''
#Task for multipul-if
#details for studnt age =18 above,marks=70 above,attendence=80 .
'''age=int(input("enter the age:"))
marks=int(input("enter the marks:"))
attendence=int(input("enter the attendence:"))
if age>=18:
    print("eligible for sholarship")
if marks>=70:
    print("allow to college")
if attendence>=80:
    print("allow to the exam")'''
#Nested-if(if inside if that is nested if):
'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("greater")'''
'''a=4
b=8
if a==b:
    print("less")
    if b>a:
        print("greater")'''
'''a=4
b=8
if a==b:
    print("less")
if b>a:
    print("greater")'''
'''a=4
b=8
if a<b:
    print("less")
    if b==a:
        print("greater")'''
'''a=4
b=8
if a<b:
    print("less")
    if b==a:
        print("greater")
    else:
        print("false")'''
'''a=4
b=8
if a>b:
    print("less")
    if b>a:
        print("greater")'''
'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("greater")
else:
    print("true")'''

'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("greater")
    else:
        print("true")
else:
    print("false")'''

'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("greater")
    elif a!=b:
        print("not equal")
    else:
        print("true")
else:
    print("false")'''
#Task for nested-if:
#Social media login:
'''username=input("enter the user name :")
password=int(input("enter the password"))
if username=="Divya":
    if password==1234:
        print("login succussfull")
    else:
        print("invalid crendintial")'''
#By using if condition.
username=input("enter the user name :")
password=int(input("enter the password:"))
if username=="Divya" and password==1234:
    print("login succussfull")
else:
    print("invalid crendintial") 

    
        




    
    

    
    
    
          
    
    
    
    
















    


