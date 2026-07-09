precio1 = float(input("Ingrese el precio del primer producto: "))
precio2 = float(input("Ingrese el precio del segundo producto: "))
precio3 = float(input("Ingrese el precio del tercer producto: "))

totalsiniva = precio1 + precio2 + precio3
iva = totalsiniva * 0.19
total = totalsiniva + iva

print("Total sin IVA:", totalsiniva)
print("IVA (19%):", iva)
print("Total a pagar:", total)