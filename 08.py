def contar_bloques(n):
    if n == 1:
        return 1
    else:
        return n + contar_bloques(n - 1)

n = int(input("Ingrese la cantidad de bloques del nivel más bajo: "))
print("Total de bloques necesarios:", contar_bloques(n))