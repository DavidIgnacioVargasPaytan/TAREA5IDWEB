def agregar_o_actualizar(inventario):
    producto = input('Ingresa el nombre del producto: ')
    cantidad = int(input('Ingresa la cantidad: '))
    
    if producto in inventario:
        print('El producto ya existe, se actualizará la cantidad.')
        inventario[producto] += cantidad
    else:
        print('El producto no existe, se agregará al inventario.')
        inventario[producto] = cantidad

def mostrar_inventario(inventario):
    print('\nInventario completo:')
    for producto, cantidad in inventario.items():
        print(f'{producto}: {cantidad}')

def buscar_producto(inventario):
    producto = input('Producto a buscar: ')
    
    if producto in inventario:
        print('La cantidad de ',producto,' es: ',inventario[producto])
    else:
        print('Ese producto no está en el inventario.')

inventario = {}

while True:
    print('\n=== MENU ===')
    print('1. Agregar o actualizar producto')
    print('2. Mostrar inventario')
    print('3. Buscar producto')
    print('4. Salir')
    
    opcion = input('Elige una opción: ')
    
    if opcion == '1':
        agregar_o_actualizar(inventario)
    elif opcion == '2':
        mostrar_inventario(inventario)
    elif opcion == '3':
        buscar_producto(inventario)
    elif opcion == '4':
        print('Fin del programa.')
        break
    else:
        print('Opción no válida.')