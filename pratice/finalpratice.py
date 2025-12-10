def dataPlanCost(gb):
    if gb < 5:
        cost= 20
    else:
        cost= 20+3*(gb-5)
    if cost>=35:
        cost=35
    return cost 

def tablesNeeded(total_people):
    if total_people%4==0:
        tables= total_people//4
    else:
        tables=total_people//4+1
    return tables 

def temperatureFeeling(temp):
    if temp <40:
        return "Freezing"
    elif temp>= 40 and temp <60:
        return "cool"
    elif temp >=60 and temp <75:
        return "Pleasent"
    elif temp >=75 and temp <90:
        return "Warm"
    else:
        return "hot"
    
def maskConsonants(text):
    str1=""
    vowles='aeiou'                      #aeiou
    for ch in text:
        if ch in vowles:
            str1+=ch
        else:
            str1+="_"
    return str1 


def sumSquareDouble(n):
    sum=0
    for i in range(1,n+1):
        if i % 3 == 0:
            sum+= i**2
        else:
            sum+=i*2
    return sum 

def main():
    print(temperatureFeeling(90))
    print(maskConsonants("apple"))
    print(sumSquareDouble(4))




if __name__=="__main__":
    main()