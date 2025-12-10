#Jackosn McCarty 
#final pratice problems 

# 1. Write a Python function count_vowels that, given a string, returns the number of vowels in
# the string (a character is defined to be a vowel if it is one of 'a', 'e', 'i', 'o', or 'u' or the uppercase
# equivalent). For example, given string "Aardvark", the function returns 3.


def count_vowels(s):
    count=0
    vowles="aeiouAeiou"
    for ch in s:
        if ch in vowles:
            count+=1
    return count 

# 2. A Lucas sequence is a sequence of integers in which each number (except the first two) is the
# sum of the previous two numbers in the list. The first two are arbitrary. Write a Python function
# is_lucas_sequence that takes a list of integers and returns True if the list is a Lucas sequence,
# and False otherwise. The function returns True for any sequence of two or fewer numbers. For
# example: given the list [-7, 5, -2, 3, 1, 4, 5], the function should return True.
def is_lucas_sequence(my_list):
    if len(my_list)<=2:
        return False
    for i in range(2,len(my_list)):
        if my_list[i] != my_list[i-1]+my_list[i-2]:
            return False
        return True 
    
# 3. Donuts are $1 each or $10 for a dozen. Coffees are $1.50 each, but you get a free coffee for
# each dozen donuts you buy. Write a Python function coffee_break that, given the desired
# number of donuts and coffees, returns the (best) price. For example: for 33 donuts, the function
# returns $29, since 33 is two dozen plus 9 single donuts. For 33 donuts and 4 coffees, the
# function returns 31.50: since a dozen costs only $1 more than 9 singles, and that's less than the
# cost of a coffee, you'd buy three dozen and pay 1.50 more for the fourth coffee.
# def coffee_break(num_donuts, num_coffees):
#     extras=num_donuts%12
#     dozens=num_donuts//12
#     if 10-extras 

# Write a Python function print_pattern that, given any positive number n, produces n lines
# of output in the pattern illustrated below for the case n = 5:
# 5 4 3 2 1
# 4 3 2 1
# 3 2 1
# 2 1
# 1
def print_pattern(n):
    for i in range(n,0,-1):
        for j in range(i,0,-1):
            print(j,end=" ")
        print()
        
# 6. Consider the Python function:
# def mystery(x, y):
# result = False
# if x > y:
# if y != 0:
# result = True
# if x == 0:
# result = True
# return result
# Notice that the function includes three conditional ("if") statements. Rewrite the function so that
# it produces exactly the same results, but does not include any conditional statements. (Partial
# credit may be given if you do it with just one "if" statement.)
def mystery(x, y):
    result = False
    if x > y:
        if y != 0:
            result = True
    if x == 0:
        result = True
    return result
def mystery2(x,y):
    return (x>y and y !=0) or(x==0)


def main():
    input_val="Aardvark"
    answer=count_vowels(input_val)
    print(f"num of vals is {answer}")
    print("----------------------")
    input_val=[-7, 5, -2, 3, 1, 4, 5]
    answer=is_lucas_sequence(input_val)
    print(answer)
    print("----------------------")
    print("Testing print_pattern(5)...")
    print("---------------------------")
    print_pattern(5)
    print("__________----")
    print(mystery(5,2))
    print("-----------------------")
    print(mystery2(5,2))



if __name__=="__main__":
    main()
