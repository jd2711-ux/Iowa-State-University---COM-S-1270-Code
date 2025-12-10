# Jackson McCarty                      10/28/2025
# This code takes a string input and checks if it is a plandrome or not

def getStrings():
    words=[]
    while True:
        s=input("Enter a string or * to end: ")
        if s == "*":
            break 
        words.append(s)
    return words 

def palindromeList(pList):
    l=len(pList)
    for i in range(l//2):
        if pList[i]!= pList[l-1-i]:
            return False 
    return True 
    

def main():
    pList=getStrings()
    answer=palindromeList(pList)
    print("Is the list a plaindrome",answer)


if __name__=="__main__":
    main()