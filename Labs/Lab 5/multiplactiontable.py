# Jackson McCarty       10/07/2025


def multiplactionTable(lowNum,highNum):
    for i in range(lowNum,highNum+1):
        for j in range(lowNum,highNum+1):
            print(str(i*j).rjust(4),end="") 
        print()
            
            
   






def main():
    lowNum=int(input("Enter the low number: "))
    highNum=int(input("Enter the high number: "))
    multiplactionTable(lowNum,highNum)









if __name__=="__main__":
    main()