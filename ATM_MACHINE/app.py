print("---Welcome Please make an account---")
balance = int(input("Enter your inital Balance: "))
pin = int(input("Set your pin: "))
print("Reading your card ......")
while True:
    print("---Welcome To ATM Machine---")
    print("1. See account Balance")
    print("2. Deposit amount")
    print("3. Withdraw amount")
    print("4. change PIN")
    print("5. Exit")
    choice = int(input("Enter you choice: "))
    if choice not in[1,2,3,4,5]:
        print("Invalid choice!")
    else:
        pincode = int(input("Enter your pin: "))
        if(pincode != pin):
            print("Invalid PIN")
            break
        else:
            match choice:
                case 1:
                    print("Balance: ", balance)
                case 2:
                    deposit = int(input("Enter the amount you want to deposit: "))
                    balance += deposit
                    print("Current Balance: ", balance)
                case 3:
                    withdraw = int(input("Enter the amount you want to withdraw: "))
                    if(withdraw > balance):
                        print("Withdrawal amount is greater than the balance")
                    else:
                        balance -= withdraw
                        print("Current Balance: ", balance)
                case 4:
                    oldpin = int(input("Enter the old pin: "))
                    if(oldpin != pin):
                        print("Wrong Pin")
                        break
                    else:
                        newpin = int(input("Enter your new pin: "))
                        pin = newpin
                case 5:
                    print("Returning Please take your card .....")
                    break