balance=10000
pin="1234"
transacitons=[]

def check_balance():
  print(f"\n Current Balance: ₹{balance:.2f}")

def deposit():
  global balance

  try:
    amount=float(input("\n Enter deposit amount: ₹"))

    if amount <=0:
      print("Amount must be grater than 0.")
      return

    balance +=amount
    transacitons.append(f"Deposited ₹{amount:.2f}")

    print(f"₹{amount:.2f} deposited successfully.")
    print(f"New balance: ₹{balance:.2f}")
  except ValueError:
    print("Enter a valid amount.")

def withdrow():
  global balance
  try:
    amount=float(input("Enter withdrawal amount: ₹"))

    if amount <=0:
      print("Amount must be greater than 0.")
      return
    if amount > balance:
      print("Insufficient balance.")
      return

    balance -= amount
    transacitons.append(f"Withdrawn ₹{amount:.2f}")
    print(f"Please collect ₹{amount:.2f}.")
    print(f"Remaining Balance: ₹{balance:.2f}")

  except ValueError:
    print("Enter a valid amount")


def show_transactions():
  if not transacitons:
    print("\n No transaction yet.")
    return

  print("\n Transaction hisory")
  print("-"*35)

  for transaction in transacitons:
    print(transaction)
print("="*40)
print("    WELCOME TO ATM")
print("="*40) 

attempts =3
while attempts >0:
  entered_pin=input("\nEnter your 4-digits pin:")

  if entered_pin == pin:
    print("\nPIN verified successfully!")
    break

  attempts -=1
  print("Incorrect PIN")
  print(f"Attempts remaining: {attempts}")

else:
  print("\n You account has been loacked.")
  exit()

while True:
  print("\n"+"="*35)
  print("        ATM MENU")
  print("="*35)
  print("1. Check Balance")
  print("2. Deposit Money")
  print("3. Withdraw Money")
  print("4. Transaction History")
  print("5. Exit")
  choice = input("\nEnter your choice: ")


  if choice == "1":
    check_balance()

  elif choice == "2":
    deposit()

  elif choice == "3":
    withdrow()

  elif choice == "4":
    show_transactions()

  elif choice== "5":
    print("\nThan you for using our ATM!")
    print("Plese take your card")
    break

  else:
    print("Invalid choice. Please try again")

 