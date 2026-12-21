nIncial = int(input("Introduce un numero inicial: "))
nFinal = int(input("Introduce un numero final: "))
nMultTres = []

print("El numero inicial es:", nIncial)
print("El numero final es:", nFinal)

for i in range(nIncial, nFinal + 1):
    if i % 3 == 0:
        print(i, "es múltiplo de 3")
        nMultTres.append(i)

print("Los números múltiplos de 3 son:", nMultTres)