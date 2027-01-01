#control flow statements 
# if else
# loops
# functions 

# if else

age = int(input("Tell me your age:"))
if(age>=18):  
    print("you can vote")
else:
    print("Sorry you cant vote")


# take two inputs and find the greater number

num1 =int(input("enter num1:"))
num2 =int(input("enter num2:"))

if(num1>num2):
    print(f"{num1} is greater than{num2}")
elif(num1==num2):
    print(f"both numbers are equal")
else:
    print(f"{num2} is greater than{num1}")

#take money as input and decide what you will have 10 = kurkure,20 =  choco bar , 100 = momos , 500 = host a party 
money = int(input("enter your amount:"))

if(money == 10):
    print("i will have kurkure")
elif(money == 20):
    print("i will have choco bar")
elif(money == 100):
    print("i will have momos")
elif(money == 500):
    print("i will host a party")
else:
    print("dekha jaega !!")
