#Jackson McCarty                                09/15/2025
#Lab 2                                          Finding distance using speed and time

#Distance=speed * Time
#url:https://byjus.com/distance-speed-time-formula/
#Author:N/A
#Date: N/A
#Date accessed:09/15/2025
# a=int(input("Please enter a speed of meters per second: "))
# b=int(input("Please enter a time of seconds: "))
# distance=c=a*b
# print(f"The distance in meters of a thing going a speed of {a} meters per second at a time of {b} seconds is {c}")
# print(f"The distance = {c} meters")



def distanceSpeedTime(a,b):
    return a*b






def main():
    a=int(input("Please enter a speed of meters per second: "))
    b=int(input("Please enter a time of seconds: "))
    answer=distanceSpeedTime(a,b)
    print("The distance is",answer)







if __name__=="__main__":
    main()