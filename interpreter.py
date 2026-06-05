x, y, z = input("Expression: ").split()

x = float(x)
z = float(z)

if y == "+":
    print(x + z)
elif y == "-":
    print(x - z)
elif y == "*" or y =="x" or y == ".":
    print(x * z)
elif y == "/":
    print(x / z)