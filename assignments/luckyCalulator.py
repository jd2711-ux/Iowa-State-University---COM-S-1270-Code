#Jackson McCarty                9/23/2025
#Assignent #2
# This will be a calulator with the 7 main opperations and can give you a lucky number 
import random 
import math 

print("Lucky Calculator!")
print("By: Jackson McCarty")
print("[COM S 127 section 4]")
def add(a,b):
    answer=a+b
    return answer 
def subtract(a,b):
    answer=a-b
    return answer
def multpily(a,b):
    answer=a*b
    return answer
def divide(a,b):
    if b==0:
        return " Error can't divide by zero"
    answer=a/b
    return answer 
def modulus(a,b):
    if b==0:
        return "Error can't divide by zero"
    answer=a%b
    return answer 
def floordivision(a,b):
    if b==0:
        return "Error can't divide by zero"
    answer=a//b
    return answer 
def exponent(a,b):
    answer=a**b
    return answer 
def luckycalulator(a,b):
   answer=random.randrange(1,100)
   return answer 

    





caluation=input("Choose a caluation to make (+,-,*,/,**,%,//,lucky calulator)")
Val1=int(input("Enter an integer: "))
Val2=int(input("Enter another integer: "))
if caluation == '+':
    returnvalue=add(Val1,Val2)
elif caluation == '-':
    returnvalue=subtract(Val1,Val2)
elif caluation == '*':
    returnvalue=multpily(Val1,Val2)
elif caluation == '/':
    returnvalue=divide(Val1,Val2)
elif caluation=='//':
    returnvalue=floordivision(Val1,Val2)
elif caluation=='**':
    returnvalue=exponent(Val1,Val2)
elif caluation=="%":
    returnvalue=modulus(Val1,Val2)
elif caluation=='lucky calulator':
    returnvalue=luckycalulator(Val1,Val2)
else:
    caluation="Error: enter one of the valid calulations"
    Val1="Error: make sure to enter an integer"
    Val2="Error: make sure to enter an integer"


print(f"Your answer is: {returnvalue}" )







   



