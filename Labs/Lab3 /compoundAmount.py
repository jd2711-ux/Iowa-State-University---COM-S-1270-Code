#Jackson McCarty                                09/15/2025
#Lab 2                                          Finding compound amount

#accrued_amount = principal * (1 + (rate/100) / number_compounds)**(number_compounds * time)
#url:https://www.investopedia.com/terms/c/compoundinterest.asp
#Date: September 10 2025
#Author: Jason Fernando 
#Date accessed:09/15/2025
# import math 
# a=int(input("Please enter a value for principal amout: "))
# b=int(input("Please enter a value for intrest rate(as a pecentage but leave out %): "))
# c=int(input("Please enter a value for the number of times the interest compounds in a year: "))
# d=int(input("Please enter a number of years: "))
# e=accured_ammount= a*(1+(b/100)/c)**(c*d)
# print(f"The accured amount of these values = {e}")
import math 



def compoundAmount(a,b,c,d):
    return a*(1+(b/100)/c)**(c*d)







def main():
    a=int(input("Please enter a value for principal amout: "))
    b=int(input("Please enter a value for intrest rate(as a pecentage but leave out %): "))
    c=int(input("Please enter a value for the number of times the interest compounds in a year: "))
    d=int(input("Please enter a number of years: "))   
    answer=compoundAmount(a,b,c,d)
    print("The compound amount is",answer)






if __name__=="__main__":
    main()


