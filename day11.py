# variable scope and scope evaluation

# global version
# def function1(x):
#     print(x)
#
# def function2(y):
#     print(y)
#
# x,y=10,20
#
# function1(x)
# function2(y)


# built-in version
# from math import e
# def function3():
#     print(e)
#
# e=12
#
# function3()


#                              BANKER PROGRAM


def show_balance(balance):
    print(f" Your current balance is ${balance:.2f}")

def deposit():
    amount = float(input("Enter amount to deposit: "))
    if amount<0:
        print("Please enter a positive amount")
        return 0
    else:
        return amount

def withdraw(balance):
    amount = float(input("Enter amount to withdraw: "))
    if amount> balance:
        print("Insufficient funds")
        return 0
    elif amount < 0:
        print("Amount must be greater than zero")
        return 0
    else:
        return amount


def main():
    balance=0
    running=True

    while running:

        print("BANKING PROGRAM")
        print("1. DEPOSIT")
        print("2. BALANCE")
        print("3. WITHDRAW")
        print("4. EXIT")

        choice=input("Enter your choice(1/2/3/4):")

        if choice=="1":
            balance=balance + deposit()
        elif choice=="2":
            show_balance(balance)
        elif choice=="3":
            balance= balance - withdraw(balance)
        elif choice=="4":
            running=False
        else:
            print("INVALID CHOICE")
    print("HAVE A NICE DAY!")

if __name__ == '__main__':
    main()



