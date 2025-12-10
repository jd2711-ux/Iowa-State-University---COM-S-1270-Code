# Jackson McCarty                   10/07/2025
# Lab 5                             code gets an input for number of rows and creates a right triangle of * with that amount or rows 


def starRightTriangle(number):
    for i in range(1,number+ 1):
        print("* " * i)


def main():
    number=int(input("The number of rows: "))
    starRightTriangle(number)


if __name__=="__main__":
    main()



