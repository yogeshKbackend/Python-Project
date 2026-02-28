from accounts import BankAccount
from CustomException.NoAccountsAvailable import NoAccountsAvaialble
from CustomException.AccountAlreadyExist import AccountAlreadyExist

accounts = {}

def main():

    while True:

        print("\nBank Management System")

        print("1 Create Account")
        print("2 Deposit")
        print("3 Withdraw")
        print("4 Balance")
        print("5 Exit")

        choice = input("Choice: ")

        try:

            if choice == "1":

                acc = input("Account number: ")

                if acc in accounts:

                    raise AccountAlreadyExist("Account already exists.")

                name = input("Name: ")

                accounts[acc] = BankAccount(acc,name)

                print("Created")


            elif choice == "2":

                acc=input("Account number: ")

                amt=float(input("Amount: "))

                if acc not in accounts:

                    raise NoAccountsAvaialble()
                

                accounts[acc].deposit(amt)


            elif choice=="3":

                acc=input("Account number: ")

                if acc not in accounts:

                    raise NoAccountsAvaialble()

                amt=float(input("Amount: "))

                accounts[acc].withdraw(amt)


            elif choice=="4":

                acc=input("Account number: ")

                if acc not in accounts:

                    raise NoAccountsAvaialble()

                print(accounts[acc].get_balance())


            elif choice=="5":

                break


        except Exception as e:

            print("Error:",e)


if __name__=="__main__":

    main()