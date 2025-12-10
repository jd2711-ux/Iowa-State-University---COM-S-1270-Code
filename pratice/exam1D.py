


def maskDigets(text):
    str1=""
    numbers='0123456789'
    for ch in text:
         if ch in numbers:
              str1+= "#"
         else:
              str1+=ch 
    return str1


def maskDigets2(text):
    str1=""
    numbers='0123456789'
    for ch in text:
         if ch in numbers:
               str1+="#"
         else:
             str1+="#"
    return str1 

def main():
     print(maskDigets("My pin is 1234"))
     print(maskDigets2("My pin is 1234"))


if __name__=="__main__":
     main()
            
        
         
        