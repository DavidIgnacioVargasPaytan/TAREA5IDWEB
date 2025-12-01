def contar_vocales(texto):
    a=0
    e=0
    i=0
    o=0
    u=0
    
    vocales=0
    for letra in texto:
        if letra == "a":
            a += 1
        elif letra == "e":
            e += 1
        elif letra == "i":
            i += 1
        elif letra == "o":
            o += 1
        elif letra == "u":
            u += 1
    
    vocales = a + e + i + o + u
    return vocales, a, e, i, o, u

texto = input('Ingrese el texto: ')
vocales,a,e,i,o,u = contar_vocales(texto)
print('Numero total de vocales:', vocales)
print('a:',a)
print('e:',e)
print('i:',i)
print('o:',o)
print('u:',u)