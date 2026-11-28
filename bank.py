print("Before Swapping")

balance1 = float(input("Enter Account 1 Balance: "))
balance2 = float(input("Enter Account 2 Balance: "))

print("\nAccount 1 Balance:", balance1)
print("Account 2 Balance:", balance2)

temp = balance1
balance1 = balance2
balance2 = temp

print("\nAfter Swapping")

print("Account 1 Balance:", balance1)
print("Account 2 Balance:", balance2)