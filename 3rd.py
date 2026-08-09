import random
print("="*40)
print("DICE ROLLER SIMMULATOR")
print("="*40)

while True:
  print("\n1. Roll One Dice")
  print("2.Roll Two Dice")
  print("3.Exit")

  choice=input("Enter your choice:")
  if choice =="1":
    dice =random.randint(1,6)
    print(f"\n You rolled: {dice}")

  elif choice =="2":
    dice1=random.randint(1,6)
    dice2 = random.randint(1, 6)
    print(f"\n🎲 Dice 1: {dice1}")
    print(f"🎲 Dice 2: {dice2}")
    print(f"➕ Total: {dice1 + dice2}")

  elif choice =="3":
    print("\n Thanks for playing!")
    break
  else:
    print("Invalid Choice! Try Again.")

  
