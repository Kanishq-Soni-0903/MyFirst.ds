#all about comments 
"""paragraph comments /doc string
1.____________
2.____________
3.____________"""

# commenting 
# multiple lines 
# at once use select + {ctrl + /}

print("hello world")

#variables
a="string1"
b=21
print(a)
print(b)

#variable naming conventions
PascalCase = "this is pascal case"
camelCase = "this is camel case"
snake_case = "this is snake case"

#data types
#Numerical data types 
    #integers 
num1=20
    #float
num2=10.1 #or 
num3=2/5
    #complex
num4 = 5j

#strings
name="Lorem Ibsum"
age="22 years 9 months"
print(f"hello {name} your age is {age}") #result : hello Lorem Ibsum your age is 22 years 9 months

#Boolean
    #this data type store value only in True or False form
bool1=True
bool2=False
print(f"bool1={bool1} and bool2={bool2}") #result : bool1=True and bool2=False

# some operations on string data type 

#positive indexing
text = "hello world"
print(text[0])  # prints 'h'
print(text[6])  # prints 'w'
#negative indexing
print(text[-1])  # prints 'd'

#slicing // when we want to extract a portion of a string we use slicing
print(text[0:5:1])  # prints 'hello'
print(text[6:11:1])  # prints 'world'

#start stop steps

test_string1="hurrah"
print(test_string1[0:6:2])  # prints 'hra'
print(test_string1[0:6:3])  # prints 'hr'
print(test_string1[:])  # prints 'hurrah' default start=0, stop=len(string), step=1
print(test_string1[::2])  # prints 'hra' default start=0, stop=len(string), step=2
print(test_string1[3:0:-1])  # prints 'rru' start=3, stop=0, step=-1(move backward)

test_string2="sheryians"
print(test_string2[0:9:1])  # prints 'sheryians'
print(test_string2[3::-1])  # prints 'rehs' start=3, stop=omitted(defaults to before thebeginning of the string), step=-1
print (test_string2[-1::-2]) # prints 'sayes' 

test_string3="Malayalam"
print (test_string3[-1::-1]) # prints 'malayalaM' start=-1, stop=omitted, step=-1

#one more python concept about the strings is : strings in python are immutable,
#this means we cannot directly change an individual character of an existing string Eg:
text2 = "hello"
text2[0]="H" #TypeError