#tASK IS vowels or consonants.
'''word="codegnan"
vowels=" "
consonants=" "
for i in word:
    if i in "aeiouAEIOU":
        vowels=vowels+i
    else:
        consonants=consonants+i
print("vowels:",vowels)
print("consonants:",consonants)'''

#sum of tge even numbers without using sum:
a=[10,20,30,40,50,60]
total=0
for i in a:
    if i%2==0:
        total=total+i
print("sum of all even a:",total)        
        
