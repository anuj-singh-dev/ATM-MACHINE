# atm machine

balance = 10000
logged_in = False
history =[]
max_attempts = 3

#decorator
def login_required(func):
    global max_attempts
    attempts = 0
    while attempts < max_attempts:  
        attempts += 1

        def wrapper(*args, **kwargs):
            if not logged_in:
                print("Please Login First")
                return
            return func(*args, **kwargs)
        return wrapper
    return "Failed"

# LOGIN FUNCTION
def login():
    global logged_in

    max_attempts = 3
    for attempts in range(max_attempts):


     pin = input("Enter Your Pin:")
     if pin == "1234":
         logged_in = True
         print("Login Successful")
     else:
         remaining_attempts = max_attempts - attempts -1
         print(f"invalid pin! attempts left{remaining_attempts}")

    
    print("Account Locked")
    return False
        
# check balance
@login_required
def check_balance():
    print(f"current balance{balance}")

@login_required
def deposit(amount):
    global balance

    balance += amount
    history.append(f"deposit{amount}")
    print(f"{amount}deposit successfully")
    print(f"New balance{balance}")

#withdraw amount
@login_required
def withdraw(amount):
    global balance

    if amount>balance:
        print("insufficient fund")

    else:
        balance -= amount
        history.append(f"Withdrawl{amount}")
        print(f"{amount} withdrwal successful")
        print(f"New Balance{balance}")

# TRANSACTION HISTORY
def show_history():
    if len(history)== 0:
        print("No Transaction History")

    else:
        print("\n Transaction History")

        for transaction in history:
            print(transaction)

#main program
login()

if not login():
    exit()
while True:
    
    print("Enter your Choice:")
    print("1. Check Balance")
    print("2. Deposit Fund")
    print("3. withdraw Fund")
    print("4. Transaction History")
    print("5. Exit")
    
    choice = input("Enter Your Choice:")

    if choice == "1":
        check_balance()

    elif choice == "2":
        amount = int(input("Enter The Amount:"))
        deposit(amount)

    elif choice == "3":
        amount = int(input("Enter The Amount"))
        withdraw(amount)

    elif choice == "4":
        show_history()

    elif choice == "5":
        print("Thank You For Using ATM")
        break

    else:
        print("Invalid Choice")


