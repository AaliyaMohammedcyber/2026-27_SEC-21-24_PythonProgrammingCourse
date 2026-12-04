balance = 1000

def deposit():
    global balance
    amount = int(input("Enter deposit amount: "))
    balance += amount

def show_balance():
    balance = 500
    print("Local Balance =", balance)

deposit()

print("Actual Balance =", balance)

show_balance()

print("Actual Balance after function =", balance)