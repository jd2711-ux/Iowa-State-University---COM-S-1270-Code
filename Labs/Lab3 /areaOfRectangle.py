#Jackson McCarty                                09/15/2025
#Lab 2                                          Finding the area of a rectangle

#area=length*width
#url:https://byjus.com/maths/area-of-rectangle/
#Author:N/A
#Date: Febuary 23 2020
#Date accessed:09/15/2025
 


def areaOfRectangle(base,height):
    return base * height 


def main():
    base=int(input("Please enter the base integer: "))
    height=int(input("Please enter a height integer: "))
    answer=areaOfRectangle(base,height)
    print("the area of the rectangle is:", answer)






if __name__ == "__main__":
    main()



    













