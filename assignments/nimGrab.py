# Jackson McCarty                      10/06/2025
# assignment 3 
# This code is for the game called Nim 


import random 

def printItems(s):
    print("|"*s)


def againstComputer():
    sticks=random.randint(20,25)
    print(f"Sticks left {sticks}")
    printItems(sticks)




def main():
    while True:
        choice=input("Do you want to play the nim game of [s]ticks, read the [r]ules or [e]nd the game: ")

    againstComputer


if __name__=="__main__":
    main()
