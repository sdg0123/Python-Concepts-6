n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /, //, %, **): ")

# Use eval to calculate directly
result = eval(f"{n1} {op} {n2}")

print("Result:", result)