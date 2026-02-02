import os

# Function to clear screen
def clear_screen():
    # Works for Windows and Mac/Linux
    os.system('cls' if os.name == 'nt' else 'clear')

correct_pin = "1234"  # you can change this to any PIN you want

pin = input("Enter your PIN: ")

if pin != correct_pin:
    print("Incorrect PIN. Exiting program...")
    exit()  # exits the program immediately

print("\nPIN accepted.\n")
clear_screen()
balance = 2000  # starting balance


def atm_menu():
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    print("====================")

while True:
    clear_screen()
    atm_menu()
    choice = input("Enter your choice (1-4): ")

    # Check Balance
    if choice == "1":
        clear_screen()
        print(f"Your current balance is: R{balance}")
        input("\nPress Enter to continue...")

    # Deposit Money
    elif choice == "2":
        clear_screen()
        amount = input("Enter amount to deposit: R")
        if amount.isdigit():
            amount = float(amount)
            balance += amount
            print(f"R{amount} deposited successfully!")
            print(f"New balance is: R{balance}")
        else:
            print("Invalid amount! Please enter numbers only.")
        input("\nPress Enter to continue...")

    # Withdraw Money
    elif choice == "3":
        clear_screen()
        amount = input("Enter amount to withdraw: R")
        if amount.isdigit():
            amount = float(amount)
            if amount <= balance:
                balance -= amount
                print(f"R{amount} withdrawn successfully!")
                print(f"New balance is: R{balance}")
            else:
                print("Insufficient balance.")
        else:
            print("Invalid amount! Please enter numbers only.")
        input("\nPress Enter to continue...")

    # Exit
    elif choice == "4":
        clear_screen()
        print("Thank you for using the ATM. Goodbye!")
        break

    # Invalid Option
    else:
        clear_screen()
        print("Invalid choice! Please select 1–4.")
        input("\nPress Enter to continue...")
