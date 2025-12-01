def es_primo(num):
    if num < 2:
        return False
    
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def comprobarPrimo(bool):
    if(bool):
        print('Es un numero primo')
    else:
        print('El numero no es primo')

numero1 = int(input('Ingresa el numero 1: '))
numero2 = int(input('Ingresa el numero 2: '))
numero3 = int(input('Ingresa el numero 3: '))

comprobarPrimo(es_primo(numero1))
comprobarPrimo(es_primo(numero2))
comprobarPrimo(es_primo(numero3))