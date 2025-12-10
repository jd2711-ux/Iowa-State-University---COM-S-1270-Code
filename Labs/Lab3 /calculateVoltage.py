#Jackson McCarty                                09/15/2025
#Lab 2                                          Calulating Voltage using current and resistance 

#voltage = current * resistance
#url:https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/voltage-current-resistance-relate/
#Date: N/A
#author: N/A
#Date accessed:09/15/2025
# a=int(input("Please enter a value for current: "))
# b=int(input("Please enter a value for resistance: "))
# c = voltage = a*b
# print(f"The Voltage of an object with a current of {a} and a resistance of {b} is {c}")
# print(f"Voltage = {c}")

def calculateVoltage(a,b):
    return a*b




def main():
    a=int(input("Please enter a value for current: "))
    b=int(input("Please enter a value for resistance: "))
    answer=calculateVoltage(a,b)
    print("The voltage is ",answer)








if __name__=="__main__":
    main()