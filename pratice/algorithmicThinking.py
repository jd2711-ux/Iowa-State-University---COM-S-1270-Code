#praticing the algorthimc thinking/ exam 1


def nexTen(number):
    if number %10==0:
        return number 
    else:
        return (number//10+1)*10
def main():
    number=int(input("please enter a number: "))
    a=nexTen(number)
    print(a)

if __name__=="__main__":
    main()
