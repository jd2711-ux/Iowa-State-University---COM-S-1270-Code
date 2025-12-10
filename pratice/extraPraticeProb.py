#These are extra problems based off the origional problems 


def ticketPrice(age):
    if age < 13:
        cost=8
    elif age >= 13 and age <=64:
        cost=12
    else:
        cost=10
    return cost 

def deliveryFee(distance):
    if distance < 5:
        cost = 7
          
    else:
        cost=7+1.50*(distance-5)
    if cost>=20:
        cost=20
    return cost 
 

def vansNeeded(total_boxes):
    if total_boxes%12==0:
        vans=total_boxes//12
    else:
        vans=total_boxes//12+1
    return vans 

def tempCategory(temp):
    if temp < 32:
        return "Frezzing"
    elif temp >=32 and temp<59:
        return "Cold"
    elif temp >= 59 and temp<80:
        return "Warm"
    elif temp >=80 and temp<=99:
        return "Hot"
    else:
        return "Extreme"
    

def maskVowels(text):
    str1=""
    vowels='aeiou'
    for ch in text:
        if ch in vowels:
            str1+= '*'
        else:
            str1+=ch
    return str1

def sumEvenOdd(n):
    sum=0
    for i in range(1,n+1):
        if i%2==0:
            sum+=i**3
        else:
            sum+=i**2
    return sum 

        

             

     



def main():
    print(ticketPrice(10))
    print(ticketPrice(30))
    print(ticketPrice(65))
    print("-----------------")
    print(deliveryFee(4))
    print(deliveryFee(8))
    print(deliveryFee(20))
    print("-----------------")
    print(vansNeeded(10))
    print(vansNeeded(15))
    print(vansNeeded(40))
    print("-----------------")
    print(tempCategory(45))
    print(tempCategory(85))
    print("---------------------")
    print(maskVowels('Hello'))
    print(maskVowels('Python Rocks'))
    print(sumEvenOdd(3))
    print(sumEvenOdd(4))
    





if __name__=="__main__":
    main()