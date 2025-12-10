def sumSquareCube(n):
    sum=0
    for i in range(1,n+1):
        if i %2==0:
            sum+=i**2
        else:
            sum += i**3
    return sum 


def main():
    print(sumSquareCube(3))



if __name__=="__main__":
    main()