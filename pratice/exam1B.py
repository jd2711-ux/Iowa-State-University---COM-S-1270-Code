
def bussesNeeded(total_people):
    if total_people %50==0:
        bus= total_people // 50
    else:
        bus= (total_people//50)+1
    return bus

def main():
    print(bussesNeeded(30))
    print(bussesNeeded(60))
    print(bussesNeeded(90))
    print(30%50)


if __name__=="__main__":
    main()