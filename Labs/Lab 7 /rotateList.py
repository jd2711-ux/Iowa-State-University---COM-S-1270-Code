#Jackson McCarty     10/29/2025
#This code rotates list 
def getInts():
    intList=[]
    while True:
        userInput=input("Enter an iteger of * to end: ")
        if userInput=="*":
            break
        else:
            intList.append(int(userInput))
    return intList 

def rotateList(rot,intList):
    if len(intList)==0:
        return intList
    rot=rot%len(intList)
    return intList[-rot:]+intList[:-rot]


def main():
    intList=getInts()
    print("Your origional list is:",intList)
    rot=int(input("Please enter a number to rotate by: "))
    rotate=rotateList(rot,intList)
    print("Rotated:",rotate)


if __name__=="__main__":
    main()