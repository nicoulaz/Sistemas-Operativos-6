total = 0
precio = float(input("Ingresá el precio del producto (con 0 terminás): "))

while precio != 0:
    total = total + precio
    precio = float(input("Ingresá otro precio (con 0 terminás): "))

if total > 10000:
    descuento = total * 0.10
    total = total - descuento
    print("Se aplicó un 10% de descuento")

print("El total a pagar es:", total)