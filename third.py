# #operators 
a=100
b=2 

#(+,-,*,/,%,//,**)

print(a+b) #result : 102
print(a-b) #result : 98
print(a*b) #result : 200
print(a/b) #result : 50.0
print(a%b) #result : 0
print(a//b) #result : 50
print(a**b) #result : 10000

print(12.2*5) #result : 61.0
print(int(50/3)) #result : 16

#assignment opertors
#shorthand operators
#(+= , -= , *= , /= , //= , %= , **=)
#used when we want to perform an operation on a variable and assign the result back to the same variable

a+=10 #a = a + 10
print(a) #result : 110

b**=2 #b = b**2
print(b) #result : 4

# comparison operators 
#comparison operators results will always be in boolean
# (==,!=,<,>,<=,>=)

print(12==12.010)#False
print(45!=34)#True
print(5>5)#False
print(5<=6)#True
print(23!=23)#False

#logical operators

#(and , or , not)
a=10
b=20
c=30
d=5

#and operator 
#-> all comparisions must be true then only the result will  be true
#-> if a single comparision will be false the the main result will be false 

print(c>b and c>a and c>d) #result : True

#or operator
#->out of all the comparision if even a single comparision is true then
#  result will be true

print(12 != 12 or 34 >56 or 78 != 78 or 34 >78 ) #result : False

#not operator 
#this operator converts true to false and false to true 

print(not 12 == 12) #result : False