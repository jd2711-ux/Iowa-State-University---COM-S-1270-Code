
def evenSumCount(numbers):
    if len(numbers)<2:
        return 0
    count=0
    for i in range(len(numbers)):
        for j in range(i+1,len(numbers)):
            if (numbers[i]+numbers [j])%2==0:
                count+=1
    return count



def main():
    print(evenSumCount([1,2,3,4]))
    print(evenSumCount([2,2,2]))


if __name__=="__main__":
    main()