# Jackson McCarty                        10/07/2025
# Lab 5                   This code generates a triangle same numbers based off of the number inputed 

def sameNumberTriangle(num):
    for i in range(1,num+1):
        for l in range(i):
            print(i,end=" ")
        print()
       
    
    

def main():
    num=int(input("Please enter an integer: "))
    sameNumberTriangle(num)

if __name__=="__main__":
    main()
