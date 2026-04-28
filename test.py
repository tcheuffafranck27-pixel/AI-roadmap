def main():
    print("This software calculate your average for a sequence")
    print("Mathematics:")
    math=calc(interger())
    math=calc(interger())
    math_score= math*math_coef
    print("Your Mathematics score x Coef; ",math_score)

def interger():    
    while True:
        try:
            n= int(input("What is your score; "))
        except ValueError:
            print("It is not an interger") 
        else:
            break 
def calc(n):
    while True:
        interger()
        if n<0:
            print("A score cannot be nagative")
            continue
        else:
            return n
                     
    while True:
        math_coef= int(input("What is the coefficient; ")) 
        if math_coef<0:
            print("A coefficient cannot be negative")  
            continue
        else:
            break    


main()

