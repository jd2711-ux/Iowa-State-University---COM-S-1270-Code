# Jackson McCarty                        10/07/2025
# Lab 5                   This code generates a diamond of numbers based on the number inputed 


def numberDiamond(num):
    for i in range(1,num+1):
        print(" "*(num-i),end="")
        for l in range(1,i+1):
            print(l,end=" ")
        print()
    for i in range(num-1,0,-1):
        print(" "*(num-i),end="")
        for l in range(1,i+1):
            print(l,end=" ")
        print()
        
        


def main():
    num=int(input("Please enter an integer: "))
    numberDiamond(num)
if __name__=="__main__":
    main()