#loops
#for,while,range,break,continue,pass.
'''a=[10,20,30,40,50]
for i in a:
    print(i)'''

'''a=[10,20,30,40,50,60]
for i in a:
    print(a)'''

'''a=[10,20,30,40,50]
for i in a:
    print(i,end=" ")'''

'''a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''a=(10,20,30,40,50)
for i in a:
    print(i)
    print(type(i))
    print(type(a))'''

'''a=(10,20,30,40,50)
for i in a:
    print(i)
print(type(i))
print(type(a))'''

'''a={10,20,30,40,50}
for i in a:
    print(i)
print(type(i))
print(type(a))'''

'''a={"name":"Divya","year":2026,"month":12}
for i in a:
    print(i)
print(type(i))
print(type(a))'''

'''a={"name":"Divya","year":2026,"month":12}
for i in a:
    print(i)
for i in a.keys():
    print(i)
    print(type(a))
    print(type(i))
for i in a.values():
    print(i)
    print(type(a))
    print(type(i))
for i in a.items():
    print(i)
    print(type(a))
    print(type(i))'''

'''a={"name":"Divya","year":2026,"month":12}
print(type(a))'''

'''a=["python","java","c"]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[3.5,4.4]
fot i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[3+7j5,4+8j4]
fot i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[True,False]
fot i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[3,4.6,"python",4+4j,True,False]
print(type(a))'''


'''a="codegnan"
print(a)
for i in a:
    print(i,end="")'''
#Task:For loop.output IS ["CODEGNAN","PYTHON","COURSE"]
'''a=["codegnan","python","course"]
for i in a:
print(i.upper(),end=" ")'''

'''b=[]
for i in a:
    b.append(i.upper())
print(b)'''

#While loop:[CONTINUE SETARATION]
'''a=10
while a>1:
    print(a)
    a=a-1'''

'''a=10
while a>=1:
    print(a)
    a=a-1'''

'''a=20
while a>5:
    print(a)
    a=a-1'''

'''a=10
while a>1:
    a=a-1
print(a)'''

'''a=20
while a>5:
    print(a)
    a+=1'''

'''a=20
while a>5:
    print(a)
    a-=1'''

'''a=3
while a<30:
    print(a)
    a+=1'''

'''a=20
while a>5:
    print(a)
    a*=2'''

'''while True:
    age=int(input("enter the age:"))
    if age>=18:
        print("eligible for vote")
    else:
        print("Not eligibile for vote")'''

#Range:(The range function returns a sequence of numbers,starting from 0 by defolte and increments by one by one and stops before a specified number).
#start-stop-step:
'''for i in range(10):
    print(i)'''

'''for i in range(10,25):
    print(i)'''
#Task for range.
'''for i in range(2,20,2):
    print(i,end=" ")'''

'''for i in range(5,50,5):
    print(i,end=" ")'''

'''for i in range(0,30,3):
    print(i,end=" ")'''

#Task:Student grads.
#91-101 A grade
#81-91 B grade
#71-81 C grade
#50-70 D grade
#50 bellow fail
'''for i in range(1,6):
    marks=int(input("enter the marks:"))
    if marks>= 91 and marks<=101:
        print("A grade")
    elif marks>=81 and marks<=91:
        print("B grade")
    elif marks>=71 and marks<=81:
        print("C grade")
    elif marks>=50 and marks<=70:
        print("D grade")
    else:
        print("Fail")'''
#Task:
'''for i in range(1,20):
    print(i)'''

'''for i in range(1,50,5):
    print(i)'''

'''while True:
    num=int(input("enter the number:"))
    if num%2==0:
        print("even")
    else:
        print("odd")'''
'''while True:
    marks=int(input("enter the marks:"))
    if marks in range(91,101):
        print("Grade-A")
    elif marks in range(81,91):
        print("Grade-B")
    elif marks in range(71,81):
        print("Grade-C")
    elif marks in range(50,71):
        print("Grade-D)
    else:
        print("fail,study well....")'''

#diffrence b/w break and continou,pass:
#Break:The break statement is used to tarminate entair loop.
#continus:The continus statement is used to skips the current itaretion and rest of the code will continue.
#Pass:A pass is a null statement is dose ntg but sentaticaly we need.
        
#Break:
'''a=15
while a>1:
    print(a)
    a=a-1
    if a==7:
        break'''

'''a=15
while a>1:
    a=a-1:
    if a==7:
        break
    print(a)'''

'''a=15
while a>1:
    a=a-1
    if a==7:
        break
print(a)'''

'''for i in range(20):
    print(i)'''

'''for i in range(20):
    if i==10:
        break
    print(i)'''

'''a="python"
if a=="t":
    break
print(a)''' #error

'''a="python"
for i in a:
    if i=="t":
        break
    print(i,end=" ")'''

#continue:
'''a=10
while a>1:
    print(a)
    a=a-1
    if a==5:
        continue''' #no change

'''a=10
while a>1:
    a=a-1
    if a==5:
        continue
    print(a)'''

'''for i in range(25):
    if i==20:
        continue
    print(i)'''

'''a="python"
for i in a:
    if i=="h":
        continue
    print(i)'''

'''a="Divya"
for i in a:
    if i=="a":
        continue
    print(i)'''
#Pass:
'''a=10
while a>1:
    print(a)
    a=a-1
    if i==6:
        #pass'''

'''for i in range(8):
    if i==6:
        pass
    print(i)'''

'''for i in range(8):
    if i==6:
        pass
print(i)'''

#Task:Attdence tracker
total=int(input("enter the student:"))
present=0
absent=0
for i in range(1,total+1):
    attdence=input("enter the attdence(p/a):")
    if attdence=="p":
        present+=1
    elif attdence=="a":
        absent+=1
print("total students",total)
print("Present students",present)
print("Absent students",absent)'''      
 


    




    

       
                  

    
    
    


    

