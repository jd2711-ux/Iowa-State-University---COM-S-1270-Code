def creditCategory (score):
    if score <=580:
        return "Poor"
    elif score> 580 and score<=699:
        return "Fair"
    elif score >670 and score<=739:
        return "Good"
    elif score >739 and score<=799:
        return "Very Good"
    else:
        return "Excellent"



def main():
    print(creditCategory(300))
    print(creditCategory(600))
    print(creditCategory(799))
    print(creditCategory(805))




if __name__=="__main__":
    main()