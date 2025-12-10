def maskDigets(text):
    str1=""
    numbers="0123456789"
    for ch in text:
        if ch in numbers:
            str1+="#"
        else:
            str1+=ch
    return str1

def sumSquareCube(n):
    sum=0
    for i in range(1,n+1):
        if i%2==0:
            sum+=i**2
        else:
            sum+=i**3
    return sum 
def sumSquareCube4th(n):
    sum=0
    for i in range(1,n+1):
        if i %4==0:
            sum+=i**4
        elif i %2==0:
            sum+=i**2
        else:
            sum+=i**3
    return sum 

def main():
    print(maskDigets("my pin is 4020"))
    print(sumSquareCube(4))
    print(sumSquareCube4th(6))

if __name__=="__main__":
    main()


