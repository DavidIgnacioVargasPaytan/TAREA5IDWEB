producto1 = float(input('Ingresa el precio del producto 1: '))
producto2 = float(input('Ingresa el precio del producto 2: '))
producto3 = float(input('Ingresa el precio del producto 3: '))

total = producto1 + producto2 + producto3
IGV = total*0.18;

print('Precio total con IGV incluido:', (total+IGV))