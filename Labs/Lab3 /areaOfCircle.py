#Jackson McCarty                                09/15/2025
#Lab 2                                          Finding the area of a circle

#area=length*width
#url:https://byjus.com/maths/circumference-of-a-circle/
#Date: N/A
#Author: N/A
#Date accessed:09/15/2025
#area = math.pi * (radius ** 2)
# import math
# a=radius=int(input("Please enter the radius of a circle: "))

# area=math.pi * (radius ** 2)
# print(f"The area of a circle with a radius of {a} has an area of {area}")


import math 

def areaOfCircle(radius):
    return math.pi *(radius**2) 






def main():
    radius=int(input("Please enter the radius of a circle: "))
    answer=areaOfCircle(radius)
    print("The area of the circle is:",answer)






if __name__=="__main__":
    main()