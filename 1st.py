import random
print("=" * 40)
print(" WELOME TO GUESS THE NUMBER GAME")
print("="*40)

# generate a randum number
secret_number=random.randint(1,100)
attempts=0

while True:
  try:
    guess=int(input("\nEnter ta number between 1 and 100: "))
    attempts +=1
    if guess <1 or guess >100:
      print("Plese enter a number between 1 and 100.")
      continue

    if guess <secret_number:
      print("Too Low! Try Again.")
    elif guess > secret_number:
      print("Too High! Try Again.")
    else:
      print("\nCongratulations!")
      print(f"You guessed the correct number: {secret_number}")
      print(f"Total Attempts:{attempts}")
      break

  except ValueError:
    print("Invalid input! Please enter  only number.")

print("\n thanks for playing!")

  