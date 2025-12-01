radio = float(input('Ingresa el radio del circulo: '))
PI = 3.14159

perimetro = round(2 * PI * radio, 2)
area = round(PI * radio**2, 2)

print('Area:', area)
print('Perimetro:',perimetro)