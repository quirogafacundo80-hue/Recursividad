def suma_digitos(n):
    if n == 0:
        return 0
    return (n % 10) + suma_digitos(n // 10)

n = int(input("Ingrese un número entero positivo: "))
print(f"Suma de dígitos: {suma_digitos(n)}")