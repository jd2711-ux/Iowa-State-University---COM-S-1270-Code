#Jackson McCarty                                09/15/2025
#Lab 2                                          Finding the circumference of a circle

#circumference = 2 * math.pi * radius
#url: https://byjus.com/maths/circumference-of-a-circle/
#Author:N/A
#Date: July 23 2025
#Date accessed:09/15/2025

# import math 
# radius=int(input("Please enter the radius of a circle: "))
# circumference= 2 * math.pi * radius 
# print(f"The circumference of a cirlce with the radius of {radius} has a circumference of {circumference}")

import math 

def circleCircumference(radius):
    return 2 * math.pi * radius 




def main():
    radius=int(input("Please enter the radius of a circle: "))
    answer= circleCircumference(radius)
    print("The circumference is",answer)











if __name__=="__main__":
    main()