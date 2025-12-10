#Jackson McCarty                    10/1/2025
#function to find if a year entered is a leap year



def findLeapYear(x):
    if x%4==0:
        if x%100==0:
            if x%400==0:
                return True
            return False
        return True 
    else:
        return False 
        
                
        
         
    

            

     
        
def main():
    
    leap=int(input("Enter a year: "))
    a=findLeapYear(leap)
    if a==True:
        print(leap,"Is a leap year")
    else:
        print(leap,"Is not a leap year")












if __name__=="__main__":
    main()