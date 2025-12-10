#Jackson McCarty                                09/15/2025
#Lab 2                                          Calulateing Restance using voltage/current

#Restance=voltage/current 
#url:https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/voltage-current-resistance-relate/
#Author:N/A
#Date: N/A
#Date accessed:09/15/2025

# a=int(input("Please enter a value for voltage: "))
# b=int(input("Please enter a value for current: "))
# c=restance= a/b
# print(f"The restance of and object with a voltage of {a} divided by its current of {b} is {c}")
# print(f"the Restance is {c}")

def calculateResistance(voltage,current):
    return voltage/current


def main():
    voltage=int(input("Please enter a value for voltage: "))
    current=int(input("Please enter a value for current"))
    answer=calculateResistance(voltage,current)
    print("The restance is:",answer)
    


if __name__=="__main__":
    main()
