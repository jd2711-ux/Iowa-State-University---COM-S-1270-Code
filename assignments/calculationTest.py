#Jackson McCarty
#





import myFinaces
import myOhmsLaw
import myPhysics
import myShapes

def oneInput():
    a=int(input("enter an integer: "))
    return a 
def twoInput():
    a=int(input("enter an integer: "))
    b=int(input("enter an integer: "))
    return a, b

def threeInput():
    a=int(input("enter an integer: "))
    b=int(input("enter an integer: "))
    c=int(input("enter an integer: "))
    return a, b, c 

def fourInput():
    a=int(input("enter an integer: "))
    b=int(input("enter an integer: "))
    c=int(input("enter an integer: "))
    d=int(input("enter an integer: "))
    return a, b, c, d




def main():
    running=True
    while running:
        choose=input("Choose eihter, {s}apes,{p}hysics,{o}hms law,{f}inaces,or {q}uit: ")
        if choose == "s":
            calculation=input("enter {a} for area of circle, enter {b} for circle circumference, enter {c} for area of a rectangle, or enter {d} for rectangle permieter: ")
            if calculation=="a":
                a=oneInput()
                answer=myShapes.areaOfCircle(a)
                print("The area is",answer)
            elif calculation=="b":
                a=oneInput()
                answer=myShapes.circleCircumference(a)
                print("The circumference is",answer)
            elif calculation=="c":
                a,b=twoInput()
                answer=myShapes.areaOfRectangle(a,b)
                print("the area is",answer)
            elif calculation=="d":
                a,b=twoInput()
                answer=myShapes.rectanglePerimeter(a,b)
                print("the perimeter is",answer)
            else:
                print("Error: enter a, b, c, or d")
        elif choose=="p":
             calculation=input("either {a} for distance, or {b} for velocity: ")
             if calculation=="a":
                 a,b=twoInput()
                 answer=myPhysics.distanceSpeedTime(a,b)
                 print("the distance is",answer)
             elif calculation=="b":
                a,b,c =threeInput()
                answer=myPhysics.velocityAccelerationTime(a,b,c)
                print("the velocity is",answer)
             else:
                 print("Error: enter either a or b")
        elif choose=="o":
            calculation=input("either {a} for calculate current, {b} for calculate restiance, or {c} for calculate voltage: ")
            if calculation=="a":
                a,b=twoInput()
                answer=myOhmsLaw.calculateCurrent(a,b)
                print("the current is",answer)
            elif calculation=="b":
                a,b=twoInput()
                answer=myOhmsLaw.calculateResistance(a,b)
                print("The restiances is",answer)
            elif calculation=="c":
                a,b=twoInput()
                answer=myOhmsLaw.calculateVoltage(a,b)
                print("The voltage is",answer)
            else:
                print("Error: enter either a, b, or c")
        elif choose=="f":
            calculation=input("either {a} for compound amount or {b} for annual percentage rate: ")
            if calculation=="a":
                a,b,c,d=fourInput()
                answer=myFinaces.compoundAmount(a,b,c,d)
                print("compound intrest is",answer)
            elif calculation=="b":
                a,b,c,d=fourInput()
                answer=myFinaces.annualPercentageRate(a,b,c,d)
                print("The apr is",answer)
            else:
                print("Error: enter either a or b")





                
                 
            
                

                 



        elif choose=="q":
            running=False
            print("The end")
        else:
            print("Error: enter s, p, o, f, or q")


            


































if __name__=="__main__":
    main()