username = "Pravesh"
password = "909090"
pin = "1212"

balance = 1000000


u = input("Enter Username: ")
p = input("Enter Password: ")

if u != username:
    print("Incorrect Username and Password")

elif p != password:
    print("Incorrect Password")

else:
    print("Login Successful")

    while True:
        print("\n===== MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Exit")

        option = int(input("Enter your option: "))

        if option == 1:
            user_pin = input("Enter PIN: ")
            if user_pin == pin:
                print("Balance =", balance)
            else:
                print("Incorrect PIN")

        elif option == 2:
            user_pin = input("Enter PIN: ")
            if user_pin == pin:
                amt = int(input("Enter Amount: "))
                balance += amt
                print("Deposit Successful")
            else:
                print("Incorrect PIN")

        elif option == 3:
            user_pin = input("Enter PIN: ")
            if user_pin == pin:
                amt = int(input("Enter Amount: "))
                if amt <= balance:
                    balance -= amt
                    print("Withdrawal Successful")
                else:
                    print("Insufficient Balance")
            else:
                print("Incorrect PIN")

        elif option == 4:
            user_pin = input("Enter PIN: ")
            if user_pin == pin:
                account = input("Enter Receiver Account Number: ")
                amt = int(input("Enter Amount: "))
                if amt <= balance:
                    balance -= amt
                    print("₹", amt, "Transferred to", account)
                else:
                    print("Insufficient Balance")
            else:
                print("Incorrect PIN")

        elif option == 5:
            print("Thank You")
            break

        else:
            print("Invalid Option")