def promedio_ponderado(notas, pesos):
    suma = 0
    suma_pesos = 0
    
    for i in range(len(notas)):
        suma += notas[i] * pesos[i]
        suma_pesos += pesos[i]
        
    return suma / suma_pesos

notas = []
pesos = []

print("Ingresa las notas y pesos de 3 asignaturas:")
for i in range(3):
    nota = float(input(f"Nota {i+1}:"))
    peso = float(input(f"Peso {i+1}:"))
    notas.append(nota)
    pesos.append(peso)

resultado = promedio_ponderado(notas, pesos)

print("El promedio ponderado es:", round(resultado, 2))