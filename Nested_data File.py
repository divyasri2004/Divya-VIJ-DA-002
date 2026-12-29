#Data types in nestesd_Data by using the inside the elements.
#List inside list:Working.
'''a=[[10,20],[30,40]]
print(a[0])
print(a[0][1])'''

#Tuple inside llist:Not working.
'''b=[(10,20],[30,40])
print(b[0][1])'''

#dic inside list:Working.
'''c=[{"name":"divya"},{"age":22}]
print(c[0]["name"])
print(c[1]["age"])'''

#set inside list:Working.
'''d=[{10,20},{30,40}]
print(d[0])
print(d[1])'''

#List inside dic:Not working.
'''e={"numbers":(10,20,30)}
print(e["numbers"])
print(e["numbers"][0])'''
#Tuple inside dic:Not working.
'''f={"numbers":{10,20,30}}
print(f["numbers"])'''

#Set inside dic:Not working.
'''g={"number":{10,20,30}}
print(g["number"])'''

#Set inside tuple:Not working.
'''a=({10,20},{30,40})
print(a[0][1])'''

#dic inside tuple:Working.
'''a=({"name":"divya"},{"age":22})
print(a[0]["name"])'''

#List inside tuple:working.
'''a=([10,20],[30,40])
print(a[0][1])'''


   





