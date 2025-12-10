#Jackson McCarty                                09/15/2025
#Lab 2                                          Finding Velocity 

#final_velocity = initial_velocity + (acceleration * time)
#url:https://physics.info/motion-equations/
#Author:N/A
#Date: N/A
#Date accessed:09/15/2025

# a=int(input("Please enter a value of meters per second for initial velocity: "))
# b=int(input("Please enter a value of meters per second squared for acceleration: "))
# c=int(input("Please enter a value for a time in seconds: "))
# final_velocity= a + (b*c)
# print(f"The final velocity of an object with a initial velocity of {a} meters per second, an accleration of {b} meters per second squared after the time of {c} seconds is {final_velocity}")
# print(f"the final velocity is {final_velocity}")

def velocityAccelerationTime(a,b,c):
    return a + (b*c)

def main():
    a=int(input("Please enter a value of meters per second for initial velocity: "))
    b=int(input("Please enter a value of meters per second squared for acceleration: "))
    c=int(input("Please enter a value for a time in seconds: "))
    answer=velocityAccelerationTime(a,b,c)
    print("The final velocity is",answer)


if __name__=="__main__":
    main()