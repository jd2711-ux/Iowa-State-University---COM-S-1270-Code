#Jackson McCarty            10/27/2025
# This code will find max and min of values entered from a list 


def getNum():
    numbers=[]
    while True:
        num_input=input("Enter a number or a * to stop: ")
        if num_input=="*":
            break
        numbers.append(num_input)
    return numbers 
    

def findMin(numList):
    minVal=numList[0]
    for n in numList:
        if n < minVal:
            minVal=n
    return minVal


def findMax(numList):
    maxVal=numList[0]
    for n in numList:
        if n > maxVal:
            maxVal=n
    return maxVal


def main():
    stringNumbers=getNum()
    numbers=[]
    for s in stringNumbers:
        numbers.append(int(s))

    minVal=findMin(numbers)
    maxVal=findMax(numbers)
    print("The mininum val is:",minVal)
    print("The Max val is:",maxVal)
if __name__=="__main__":
    main()