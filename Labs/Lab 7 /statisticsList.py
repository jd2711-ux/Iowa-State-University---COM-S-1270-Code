# Jackson McCarty 10/29/2025
#This code gets you a random list and finds mean and median 

# Source for mean: https://www.geeksforgeeks.org/maths/arithmetic-mean-formula/#what-is-arithmetic-mean
# Source for median: https://www.geeksforgeeks.org/python/find-median-of-list-in-python/
import random 

def generateInput():
    n=random.randrange(200,500+1)
    data=[random.randrange(1,2000+1)for i in range(n)]
    return data

def findMean(values):
    count=0
    total=0
    for v in values:
        total+=v
        count+=1
    if count==0:
        return 0
    return total/count

def findMedian(values):
    n=len(values)
    if n==0:
        return 0
    data=list(values)
    data.sort()
    mid=n//2
    if n % 2==1:
        return (data[mid])
    else:
        return (data[mid-1]+data[mid])/2
    

def main():
    randList=generateInput()
    meanVal=findMean(randList)
    medianVal=findMedian(randList)
    print(f"Mean: {meanVal} Median: {medianVal}")



if __name__=="__main__":
    main()