def nota_mas_alta(diccionario):
    nombre_max = max(diccionario, key=diccionario.get)
    return nombre_max, diccionario[nombre_max]

def promedio(diccionario):
    suma = 0
    for i in diccionario.values():
        suma += i
    
    return suma/len(diccionario)

def agregar_estudiantes():
    estudiantes = {}
    cantidad = int(input("¿Cuántos estudiantes deseas ingresar?: "))
    
    for i in range(cantidad):
        nombre = input(f"Nombre del estudiante {i+1}: ")
        nota = float(input(f"Nota del estudiante {i+1}: "))
        estudiantes[nombre] = nota
        
    return estudiantes

def mostrar_estudiantes(diccionario):
    print("\nLista de estudiantes y notas:")
    for nombre, nota in diccionario.items():
        print(f"{nombre}: {nota}")

estudiantes = agregar_estudiantes()

mostrar_estudiantes(estudiantes)

nombre_alto, nota_alta = nota_mas_alta(estudiantes)
print(f"\nEstudiante con la nota más alta: {nombre_alto} ({nota_alta})")

promedio = promedio(estudiantes)
print(f"Promedio de todas las notas: {promedio}")