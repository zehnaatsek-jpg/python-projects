balance = 50000

while True:
  print("\n1. Check balance")
  print("2. Deposit")
  print("3. Withdraw")
  print("4. Exit")
  
  choice = input("Choose your option: ")
  
  match choice:
    case "1":
      print("Your account balance is:", balance)
    case "2":
      amount = int(input("Enter deposit amount: "))
      if amount > 0:
        balance += amount   
        print("Deposit successful")
        print("New balance:", balance)
      else:
        print("Invalid input")
    case "3":
      amount = int(input("Enter withdrawal amount: "))
      if balance >= amount:
        if amount > 0:
         balance -= amount
         print("Withdrawal successful")
         print("New balance:", balance) 
      else:
        print("Invalid input")
        print("Insufficient funds")
    case "4":
      print("Thank you for using the ATM")
      break
    case _:
        print("Invalid input")
              
            