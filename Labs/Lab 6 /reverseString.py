# Jackson McCarty                        10/12/2025

# This code reverses a string in many different ways 

def reverseStringV1(str1):
    reversestr=str1[::-1]
    return reversestr
def reverseStringV2(str1):
    reverseString2=reversed(str1)
    joinstring=''.join(reverseString2) 
    return joinstring 
def reverseStringV3(str1):
    reverseString3=""
    for i in range(len(str1)-1,-1,-1):
       reverseString3+=str1[i]
    return reverseString3  

def reverseStringV4(str1):
    reversestring4=""
    for a in str1:
        reversestring4=a+reversestring4 
    return reversestring4 

def reverseStringV5(str1):
    reversestring5=""
    string=len(str1)-1
    while string >=0:
        reversestring5+=str1[string]
        string-=1
    return reversestring5

    

def main():
   str1=input("Please enter a word: ")
   reverse1=reverseStringV1(str1)
   print(reverse1)
   print("----------------------")
   reverse2=reverseStringV2(str1)
   print(reverse2)
   print("----------------------")
   reverse3=reverseStringV3(str1)
   print(reverse3)
   print("----------------------")
   reverse4=reverseStringV4(str1)
   print(reverse4)
   print("----------------------")
   reverse5=reverseStringV5(str1)
   print(reverse5)
 

if __name__=="__main__":
    main()