### `Problem 4`: Write a menu-driven program -
# 1. cm to ft
#2. km to miles
#3. USD to INR
#4. exit

print("\n----- Unit Converter Menu -----")
print("1. cm to ft")
print("2. km to miles")
print("3. USD to INR")
print("4. Exit")

choice = int(input("Enter your choice: "))

# cm to ft
if choice == 1:
    cm = float(input("Enter value in cm: "))
    ft = cm / 30.48
    print("Feet =", ft)

# km to miles
elif choice == 2:
    km = float(input("Enter value in km: "))
    miles = km * 0.621371
    print("Miles =", miles)

# USD to INR
elif choice == 3:
    usd = float(input("Enter USD amount: "))
    inr = usd * 83
    print("INR =", inr)

# Exit
elif choice == 4:
    print("Program exited.")

else:
    print("Invalid choice!")

    