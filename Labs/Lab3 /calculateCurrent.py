#Jackson McCarty                                09/15/2025
#Lab 2                                         Calculating current using voltage / resistance

#current = voltage / resistance 
#url: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/voltage-current-resistance-relate/
#Author:N/A
#Date: N/A
#Date accessed:09/15/2025
# import math
# a=int(input("Please enter a value for voltage: "))
# b=int(input("Please enter a value for resistance: "))
# c=current= a/b
# print(f"The current is {a} divided by {b} which = {c}")
# print(f"current = {c}")
import math 
def calculateCurrent(voltage,resistance):
    return voltage/resistance 




def main():
    voltage=int(input("Please enter a voltage value: "))
    resistance=int(input("Please enter a resistance value: "))
    answer=calculateCurrent(voltage,resistance)
    print("The current is:",answer)




if __name__=="__main__":
    main()