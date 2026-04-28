# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 11:57:57 2026

@author: franc
"""
"""
# To compare values of x
print("Let us compare values for x and y")
x = int(input("Enter a vlue for x, "))
y = int(input("Enter a value for y, "))

if x > y:
    print("x is greather than y")
elif x < y:
    print("x is less than y")
else:
    print("x is equal to y")    
"""
"""
# To grade a student score

score = int(input("Enter your score on 100, "))   

if score>=75 and score <=100:
    print(" Grade : A")
elif score>=60 and score <=74:
    print(" Grade : B")
elif score>=50 and score <=59:  
    print(" Grade : C")
elif score>=35 and score <=49:
    print(" Grade : D")
elif score>=101 or score <=-1:
    print(" Your score is not within the range of 0 to 100. Please enter a correct score")
else:
    print(" Grade : F")    
"""    
"""
# To grade a student score

score = int(input("Enter your score on 100, "))   

if 75<= score <=100:
    print(" Grade : A")
elif 60<= score <=74:
    print(" Grade : B")
elif 50<= score <=59:  
    print(" Grade : C")
elif 35<= score <=49:
    print(" Grade : D")
elif score>=101 or score <=-1:
    print(" Your score is not within the range of 0 to 100. Please enter a correct score")
else:
    print(" Grade : F")  
"""
"""
# To grade a student score

score = int(input("Enter your score on 100, "))   

if score >=75:
    print(" Grade : A")
elif score >=60:
    print(" Grade : B")
elif score >=50:  
    print(" Grade : C")
elif score >=35:
    print(" Grade : D")
elif score>=101 or score <=-1:
    print(" Your score is not within the range of 0 to 100. Please enter a correct score")
else:
    print(" Grade : F") 
"""

"""
# To see if a nuber is even or odd
x= int(input("Enter a value for x, "))

if x%2 == 0:
    print("even")
else:
    print("odd")
"""
"""
def main():
    x= int(input("Enter a value for x, "))
    if if_even(x):
        print("even")
    else:
        print("odd")
def if_even(n):
  if n%2 == 0:
      return True
  else:
      return False
  
main()
"""
"""
def main():
    score = int(input("Enter your score on 100, "))   
    grade(score)
    
 
def grade(n):
    if n >=75:
        print(" Grade : A")
    elif n >=60:
        print(" Grade : B")
    elif n >=50:  
        print(" Grade : C")
    elif n>=35:
        print(" Grade : D")
    elif n >=101 or n <=-1:
        print(" Your score is not within the range of 0 to 100. Please enter a correct score")
    else:
        print(" Grade : F")
        
main()        
"""

score = int(input("Enter your score on 100, "))   

match score :
    case ">=75":    
        print(" Grade : A")
    case ">=60":
        print(" Grade : B")
    case " >=50":  
        print(" Grade : C")
    case ">=35":
        print(" Grade : D")
    case ">100" |" <0":
        print(" Your score is not within the range of 0 to 100. Please enter a correct score")
 #case _:
    #print(" Grade : F") 
    
            
    































