#Trying to answer the questions to the pratice exam 

def shippingCost(weight):
    if weight <= 2:
        cost= 10
    else:
        cost=10+8*(weight-2)
    if cost>25:
        cost=25
    return cost 


def main():
    print(shippingCost(2))
    print(shippingCost(3))
    print(shippingCost(5))


if __name__=="__main__":
    main()