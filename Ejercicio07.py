while True:
    num = int(input('Ingresa el numero limite: '))
    if num > 0:
        break
    print('Numero no valido')

suma = 0

for i in range(num+1):
    suma += i

print('La suma es de', suma)