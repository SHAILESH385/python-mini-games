import random
import time
import os
score=0
print("="*45)
print("NUMBER MEMORY GAME")
print("="*45)
while True:
  number=str(random.randint(1000,9999))
  print(f"\n Remember this number:\n\n{number}")
  time.sleep(1)
  os.system("cls" if os.name=="nt"else "clear")
  guess=input("Enter the number: ")
  if guess==number:
    score +=1
    print("Correct!")
    print(f"Score: {score}")
  else:
    print("Wrong!")
    print(f"The correct number was :{number}")
    print(f"final score:{score}")
    break
print("\n Thanks for playing")