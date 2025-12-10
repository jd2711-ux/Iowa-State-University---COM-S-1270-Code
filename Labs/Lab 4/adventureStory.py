#Jackson McCarty                    10/01/2025
# This code creates a advernture story 


print("Here is your Basketball story")
print("By: Jackson McCarty")

print("You are in a big basketball game with a big desicion to make. ")
choose=input ("are going to {p}ass, or {s}hoot ")
if choose=='p':
    print("The other team takes it away.")
    next=input("Are you going to {h}ustle back, or {g}et mad and stand still: ")

    if next=='h':
        print("You go down the court and steal it back.")
        after=input("do you shoot the {b}ig shot to win, or the {l}ittle shot to tie: ")
        if after=='b':
            print("You make it and your team wins: ")
        if after=='l':
            print("You miss and the team loses")
    if next=="g":
        print("You stand still and the other team makes a big play to win the game.")
        after=input("do you go and {s}hake hands with the other team, or {g}o back to the locker room: ")
        if after=='s':
            print("you are able to walk out of the game with a little bit of pride.")
        if after=='g':
            print("you realize you made a mistake that you can't change.")


if choose=='s':
    print("You take the shot and miss the other team gets the rebound")
    next=input("are you going to try and {s}teal the ball back or, play {d}efense: ")
    if next=='s':
        print("You end of fouling and the other team gets free throws:")
        after=input("Do you want to {m}ake noise to distract the other team, or {s}tay quiet: ")
        if after=='m':
            print("you get kicked out of the game")
        if after=='s':
            print("he misses them both and you win the game.")
    if next=='d':
        print("you steal the ball back.")
        after=input("do you shoot the {b}ig shot to win, or the {l}ittle shot to tie: ")
        if after=='b':
            print("You make it and your team wins: ")
        if after=='l':
            print("You miss and the team loses")

    

