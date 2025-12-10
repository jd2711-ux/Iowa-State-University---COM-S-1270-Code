

def oddSumCount(numbers):
    if len(numbers)<2:
        return 0
    count=0
    for i in range(len(numbers)):
        for j in range(i+1,len(numbers)):
            if (numbers[i]+numbers[j])%2!=0:
                count+=1
    return count

def tripleNeighbors(s):
    result=""
    for i in range(len(s)):
        if i <len(s)-2 and s[i]==s[i+1]==s[i+2]:
            result+=s[i]*3
        else:
            result+=s[i]
    return result

def wordLengths(s):
    s=s.lower()
    for char in [".",",","!","?"]:
        s=s.replace(char,"")
    words=s.split()
    result={}
    for w in words:
        result[w]=len(w)
    return result
# def mystery(a,b):
#     return(if a % 2 == 0 or b>5) and not (a+b>10)

def calculateMembership(train,yoga,isMember):
    base=30.00
    Personal_training=15.00
    yoga_class=10.00
    tax=0.05
    subtotal=base+train*Personal_training+yoga*yoga_class
    discount=yoga//4
    subtotal-=(discount*5)
    if isMember:
        subtotal-=10
    total=subtotal*(1+tax)
    return total 





def main():
    print(oddSumCount([1,2,3,4]))
    print(tripleNeighbors("baaad"))
    print(wordLengths("The cat jumped!"))
    print(calculateMembership(2,5,True))

if __name__=="__main__":
    main()