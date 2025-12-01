def primos_en_rango(inicio, fin):
    lista_primos = []
    
    for num in range(inicio, fin + 1):
        if es_primo(num):
            lista_primos.append(num)
            
    return lista_primos

def es_primo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

inicio = int(input("Inicio del rango: "))
fin = int(input("Fin del rango: "))

primos = primos_en_rango(inicio, fin)

print("Primos en el rango:", primos)