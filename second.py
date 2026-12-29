#type casting
a=13
print(a)
print(type(a))
print(type(float(a)))

name = "s"
#name =int(name) #error
#print(type(name)) 

# type conversion

a=15.23
a=int(a) #float to int
print(type(a))
print(a)

b=10
b = float(b) #int to float
print(b)

#every data type can be converted to string using str() function
num1=str(a)
print(type(num1))
print(num1)

#falsy values in python
# 0
# 0.0
# None
# False
# ""
# {}
# []
# ()

b=0
print(bool(b)) #result :False

#input and output
name = "qwerty"
print("hello", name , "world")

#1st way we can use concatenation to format the output 
# or
"""1st way of using variables in print statement is by using concatenation. We can use
 the + operator to concatenate strings and variables. However, we need to convert 
 non-string variables to strings using the str() function before concatenation."""

b=input("enter your age: ")
print("your age is",b)

#2nd way we can use formatted string literals (f-strings) to format the output
print(f"hello {name} welcome to python")
