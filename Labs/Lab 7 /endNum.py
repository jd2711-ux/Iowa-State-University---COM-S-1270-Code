# Jackson McCarty           10/29/2025

# This soce moves a number to the end of a list 

def getInts():
    intigers=[]
    while True:
        userInput=input("Enter an iteger of * to end: ")
        if userInput=="*":
            break
        else:
            intigers.append(int(userInput))
    return intigers 


def endNum(intigers,num):
    newList=[]
    numList=[]
    for val in intigers:
        if val==num:
            numList.append(val)
        else:
            newList.append(val)
    return newList+numList


def main():
    intigers= getInts()
    print("Original list is:",intigers)
    num=int(input("Please enter a number that you want at the end: "))
    answer=endNum(intigers,num)
    print("Your new list is:",answer)


if __name__=="__main__":
    main()