def evenOdd(n):
    sum=0
    for i in range(1,n+1):
        if i%2==0:
            sum= i+0
        else:
            sum= -(i)
    return sum 
    


def main():
    print(evenOdd(4))
    


if __name__=="__main__":
    main()