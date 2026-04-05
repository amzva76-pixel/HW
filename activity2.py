
try:
    n = int(input("How many numbers would you like to enter? "))

    numbers = []

    for i in range(n):
        val = float(input(f"Enter number {i + 1}: "))
        numbers.append(val)

    
    print("\nHere are the numbers you entered:")
    for num in numbers:
        print(num)

except ValueError:
    print("Oops! Please make sure to enter valid numbers.")