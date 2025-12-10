# Jackson McCarty                           10/15/2025
# This code will find if a string has the sub string of DOG


def findSubStringV1(string,subString):
    
    return string.find(subString)

def findSubStringV2(string,subString):
    
    if subString in string:
        return string.index(subString)
    else:
        return -1
    

def findSubStringV3(string,subString):
   
    for i in range(len(string)-len(subString)+1):
        if string[i:i+len(subString)]==subString:
            return i
    return -1

    




def main():
    string=input("Please enter a string: ")
    subString=input("Please enter a sub string: ")
    result1=findSubStringV1(string,subString)
    print(result1)
    print("-------------------------")
    result2=findSubStringV2(string,subString)
    print(result2)
    print("-------------------------")
    result3=findSubStringV3(string,subString)
    print(result3)





if __name__=="__main__":
    main()