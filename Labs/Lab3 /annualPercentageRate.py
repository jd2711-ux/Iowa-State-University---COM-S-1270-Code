#Jackson McCarty                                09/15/2025
#Lab 2                                          Calulating annual percentage rate

#apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
#url:https://www.investopedia.com/terms/a/apr.asp
#Date: August 13 2025
#Author: Jason Fernando 
#Date accessed:09/15/2025
import math 
# a=int(input("Please enter a numerical value for intrest charges: "))
# b=int(input("Please enter a numerical value for fees: "))
# c=int(input("Please enter a numerical value for loan amount: "))
# d=int(input("Please enter a numerical value for days in the loan term: "))
# e=apr=(((a+b)/c)/d)*100
# print(f"The apr of intrest charges = {a}, fees = {b}, loan amount = {c}, and days in the loan term = {d} is {e} ")
# print(f"The apr of these values = {e}")


def annualPercentageRate(a,b,c,d):
    return (((a+b)/c)/d)*100
    
def main():
    a=int(input("Please enter a numerical value for intrest charges: "))
    b=int(input("Please enter a numerical value for fees: "))
    c=int(input("Please enter a numerical value for loan amount: "))
    d=int(input("Please enter a numerical value for days in the loan term: "))
    answer=annualPercentageRate(a,b,c,d)
    print("The apr is",answer)

if __name__=="__main__":
    main()
