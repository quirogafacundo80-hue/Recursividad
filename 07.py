def contar_bloques(n):
    if n == 1:
        return 1
    return n + contar_bloques(n - 1)

niveles = int(input("Ingrese el número de bloques en el nivel más bajo: "))
print(f"Total de bloques: {contar_bloques(niveles)}")