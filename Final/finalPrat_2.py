#Jackson McCarty 
#More problems form chat 


def count_consonants(s):
    count=0
    consonants="qwrtypsdfghjklzxcvbnmQWRTYPSDFGHJKLZXCVBNM"
    for ch in s:
        if ch in consonants:
            count+= 1
    return count 


def main():
    input_val="Hello"
    answer=count_consonants(input_val)
    print(answer)
