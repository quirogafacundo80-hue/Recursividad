def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# Uso
pos = int(input("Ingrese la posición hasta la que quiere la serie Fibonacci: "))
print("Serie Fibonacci:")
for i in range(pos + 1):
    print(fibonacci(i), end=" ")
print()