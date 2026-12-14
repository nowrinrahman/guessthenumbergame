import random

def game():
 luckynum = random.randint(1,100)
 while True :
   usernum = int(input("Guess the number :"))

   if usernum == luckynum:
     print("You guessed it!!!")
     break
   elif usernum > luckynum:
     print("Your luckynum is lesser than it!")
     
   else:
     print("Your luckynum is greater than it!")
game()
