# Jackson McCarty                        10/07/2025
# Lab 5                   This code generates a triangle of numbers based on the number inputed 



def numberPyramid(num):
    for i in range(1,num+1):
        space=" " * (num-i)
        print(space,end="")
        for l in range(1,i+1):
            print(l, end=" ")
        print()


def main():
    num=int(input("Enter the amount of rows: "))

    numberPyramid(num)

if __name__=="__main__":
    main()