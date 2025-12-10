#Jackson McCarty                                09/15/2025
#Lab 2                                          Finding the area of a rectangle

#perimeter = 2 * (length + width)
#url:https://byjus.com/maths/perimeter-of-rectangle/
#author:N/A
#date: N/A
#date accessed: 09/15/2025

# a=int(input("please enter the length value of a rectangle: "))
# b=int(input("Please enter the hegith value of a rectangle: "))
# c= 2 * (a+b)
# print(f"The perimeter of a rectangle is {c}")



def rectanglePerimeter(a,b):
    return 2* (a+b)



def main():
    a=int(input("please enter the length value of a rectangle: "))
    b=int(input("Please enter the hegith value of a rectangle: "))
    answer=rectanglePerimeter(a,b)
    print("The perimeter is",answer)









if __name__=="__main__":
    main()