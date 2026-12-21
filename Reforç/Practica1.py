nombre = input("Introduce tu nombre: ")
nEntradas = int(input("Cuantas entradas quieres comprar? "))
pEntradas = int(input("Introduce el precio de las entradas: "))
total = nEntradas * pEntradas

if nEntradas >= 5:
    print("Descuento aplicado")
    total -= 5
else:
    print("No hay descuento")

print("Hola", nombre, "el total a pagar es de", total, "euros.")
