def es_palindromo(palabra):
    if len(palabra) <= 1:
        return True
    if palabra[0] != palabra[-1]:
        return False
    return es_palindromo(palabra[1:-1])

p = input("Ingrese una palabra: ").lower()
print(f"¿Es palíndromo? {es_palindromo(p)}")