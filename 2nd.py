import random
choices=["Rock","Paper","Sciessors"]

user_score=0
computer_score=0

print("="*40)
print("ROCK PAPER SCISSORS ")
print("=" *40)

while True:
  print("\n Choose:")
  print("1. Rock")
  print("2. Paper")
  print("3. Scissors")
  print("4. Exit")

  choice=input("Enter your choice: ")

  if choice =="4":
    break
  if choice =="1":
    user="Rock"
  elif choice =="2":
    user="Paper"
  elif choice =="3":
    user ="Scissors"
  else:
    print("Invalid Choice!")
    continue

  computer=random.choice(choices)
  print(f"\nYou   :{user}")
  print(f"Computer:{computer}")

  if user == computer:
    print("Draw!")
  elif(
      (user == "Rock" and computer == "Scissors")
      or(user == "Paper" and computer =="Rock")
      or(user == "Scissors" and computer == "Paper")
    ):
    print("You Win!")
    user_score +=1

  else:
    print("Computer win!")
    computer_score +=1

  print(f"\nScore")
  print(f"You      : {user_score}")
  print(f"Computer : {computer_score}")

print(f"\n Final Score")
print(f"You         :{user_score}")
print(f"Computer    :{computer_score}")
print("Thanks for playing!")
