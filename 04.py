def decimal_a_binario(n):
    if n == 0:
        return ""
    return decimal_a_binario(n // 2) + str(n % 2)

num = int(input("Ingrese un número entero positivo: "))
binario = decimal_a_binario(num)
binario = binario if binario else "0"
print(f"Binario: {binario}")