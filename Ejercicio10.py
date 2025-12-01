def mcd(a,b):
    while b != 0:
        r = a % b
        a = b
        b = r
    return a

numero1 = int(input('Ingresa el numero 1: '))
numero2 = int(input('Ingresa el numero 2: '))

print('El maximo comun divisor es',mcd(numero1,numero2))