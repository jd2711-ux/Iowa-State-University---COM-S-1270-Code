# Jackson McCarty              10/14/2025
# this code checks to see if a word is a plaindrome or not 



import reverseString

def palindromeCheckV1(str1):
    plandrome=reverseString.reverseStringV1(str1)
    print(plandrome)
    if str1==plandrome:
        return f"'{str1}'is a plandrome"
    else:
        return f"'{str1}'is not a plandrome"

def plaindromeCheckV2(str1):
    if len(str1) == 1:
        return f"'{str1}' is a plaindrome"
    for i in range(len(str1)//2):
        if str1[i]!=str1[-(i+1)]:
            return f"'{str1}'is not a palindrome"
        
        
        else:
            return f"'{str1}' is a plaindrome"
    


def main():
    str1=input("Please enter a word: ")
    V1=palindromeCheckV1(str1)
    print(V1)
    print("-----------------------")
    V2=plaindromeCheckV2(str1)
    print(V2)


if __name__=="__main__":
    main()