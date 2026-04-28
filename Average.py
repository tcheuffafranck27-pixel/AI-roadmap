
print("This software calculate your average for a sequence")
#This calculate the math score
while True:
    try:
        math= int(input("What is your score in Mathematics; "))
        if math<0:
            print("A score cannot be negative") 
            continue       
        else:
            break
        
    except ValueError:
        print("It is not an interger") 
         
while True:
    try:
        math_coef= int(input("What is the coefficient: "))
        if math_coef < 0:
            print("A coefficient cannot be negative")
        else:
            break
    except ValueError:
        print("Invalid input")

math_score=math*math_coef
print("Your Mathematics score x Coef; ",math_score)
#This calculate the Futher Mathematics score
while True:
     f_math= int(input("What is your score in Futher Mathematics; "))
     if f_math<0:
        print("A score cannot be negative")
        continue
     else:
          break
while True:
    f_math_coef= int(input("What is the coefficient of Futher Mathematics; ")) 
    if f_math_coef<0:
        print("A coefficient cannot be negative")  
        continue
    else:
          break
f_math_score=f_math*f_math_coef
print("Your Futher Mathematics score x Coef; ",f_math_score)

#This calculate chemistry score 
while True:
     chem= int(input("What is your score in Chemistry; "))
     if chem<0:
          print("A score cannot be negative")
          continue
     else:
          break
while True:
    chem_coef= int(input("What is the coefficient of Chemistry; "))
    if chem_coef<0:
        print("A coefficient cannot be negative")  
        continue
    else:
          break     
chem_score=chem*chem_coef
print("Your Chemistry score x Coef; ",chem_score)

#this calculae the ict score
while True:
     ict= int(input("What is your score in ICT; "))
     if ict<0:
          continue
     else:
          break
while True:
    ict_coef= int(input("What is the coefficient of ICT; "))
    if ict_coef<0:
        print("A coefficient cannot be negative")  
        continue
    else:
          break     
ict_score=ict*ict_coef
print("Your ICT score x Coef; ",ict_score)

#This calculate the Physics score
while True:
    phy= int(input("What is your score in Physics; "))
    if phy<0:
         print("A score cannot be negative")
    else:
         break     
while True:
    phy_coef= int(input("What is the coefficient of Physics; "))
    if phy_coef<0:
        print("A coefficient cannot be negative")  
        continue
    else:
          break    
phy_score=phy*phy_coef
print("Your Physics score x Coef; ",phy_score)

T_score= int(math_score)+ int(chem_score) +int(ict_score) + int(phy_score) + int(f_math_score)
T_coef= math_coef+chem_coef+ict_coef+phy_coef+f_math_coef

print("Your total score is; ",T_score)
print("Your total coefficient is; ",T_coef)

Average = int(T_score)/int(T_coef)
print(f"Your average is, {Average}")

if Average>16:
    print("Excellent")
elif Average>14:
    print("Very Good")
elif Average>9:
    print("Good")
else:
        print("poor")