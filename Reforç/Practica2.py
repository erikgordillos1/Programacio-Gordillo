nLlista = [12, 7, 5, 20, 33, 8, 14, 9]
suma_pares = 0
contador_impares = 0
nParells = []

for i in nLlista:
    if i % 2 == 0:
        nParells.append(i)
        suma_pares += i
    elif i not in nParells:
        contador_impares += 1

print("Los números pares de la lista son:", nParells)
print("La suma de los números pares es:", suma_pares)
print("El número de números impares es:", contador_impares)

