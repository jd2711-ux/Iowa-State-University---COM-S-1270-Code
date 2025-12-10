def calculateTotal(std, prem, isMember):  
    base=12.99
    std_price=4.00
    prem_price=7.00
    tax_rate=0.07
    subtotal=base+std*std_price+prem*prem_price
    discounts=std//3
    subtotal-=(discounts*2)
    if isMember:
        subtotal-=5
    total=subtotal*(1+tax_rate)
    return total




def main():
    print(calculateTotal(4,3,False))


if __name__=="__main__":
    main()