#q1 : take 3 numbers as input and tell if numbers are equal
a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))

if(a==b and b==c ): print("all are equal")
elif(a==b or b==c or a==c): print("any two number are equal")
else : print("no number are equal")

#q2 : take gender as input and great them according to their gender
gender=input("enter your gender: ")
if(gender=="M" or gender=="m"):print("good morning sir")
else:print("good morning mam")

#q3 : extended version of q2 (also handle the wrong inputs)
gender=input("enter your gender: ")
if(gender=="M" or gender=="m"):print("good morning sir")
elif(gender=="F" or gender=="f"):print("good morning mam")
else:print("wrong input")

#unicode use ord() function to get the unicode of a character
char=input("enter a character: ")
print(f"unicode of {char} is {ord(char)}") 
#and use chr() to get the character of a unicode 
s1=int(input("enter a number :"))
print(f"character for {s1} = {chr(s1)}")

#q4 : valid voter 
age=int(input("enter your age: "))
name=input("enter your name: ")
if(age>=18):print(f"{name} you are eligible for voting")
else:print(f"{name} you will be eligible for voting after {18-age} years")

#q5 : leap year 
year = int(input("enter the year:"))
if(year % 4 ==0 and year % 100 !=0 ) or (year% 400 == 0) :
    print('leap year')
else : 
    print('not a leap year')


# q6 : vowel and consonant
s1=input("enter a character: ")
if(s1=='a' or s1=='e' or s1=='i' or s1=='o' or s1=='u' or s1=='A' or s1=='E' or s1=='I' or s1=='O' or s1=='U'):
    print(f"{s1} is a vowel")
else:
    print(f"{s1} is a consonant")



