
# 1: Number Printing Pattern
rows = int(input("Enter rows: "))

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# Work 2: Multiplication Table Generator
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

    
# Work 3: Even/Odd Number Checker
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Work 4: Sum of N Numbers
n = int(input("Enter N: "))

total = 0

for i in range(1, n + 1):
    total += i

print("Sum =", total)


# Work 5: Prime Number Checker
num = int(input("Enter a number: "))

if num < 2:
    print("Not Prime")
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")


# Work 6: Factorial Calculator
num = int(input("Enter a number: "))

fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial =", fact)


# Work 7: Fibonacci Series Generator
n = int(input("Enter number of terms: "))

a, b = 0, 1

for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b


# Work 8: Reverse Number Logic
num = int(input("Enter a number: "))

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed Number =", reverse)


# Work 9: Password Retry System
password = "admin123"

for attempt in range(3):
    user_input = input("Enter Password: ")

    if user_input == password:
        print("Access Granted")
        break
else:
    print("Account Locked")


# Work 10: ATM Menu Simulation
balance = 10000

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = float(input("Enter amount: "))
        balance += amount
        print("Deposited Successfully")

    elif choice == "3":
        amount = float(input("Enter amount: "))

        if amount <= balance:
            balance -= amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")