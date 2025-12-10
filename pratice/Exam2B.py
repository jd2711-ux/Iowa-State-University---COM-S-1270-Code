
def doubleNeighobrs(s):
    result=""
    for i in range(len(s)):
        result += s[i]
        if i< len(s)-1 and s[i] == s[i+1]:
            result += s[i]
    return result




def main():
    print(doubleNeighobrs("Hello"))

if __name__=="__main__":
    main()