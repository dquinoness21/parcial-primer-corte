def calcular_descuento(precio, descuento=10):
    descuento_aplicado = precio * (descuento / 100)
    precio_final = precio - descuento_aplicado
    return precio_final

total = 0

# Pedir al menos 3 precios
for i in range(3):
    precio = float(input("ingrese el precio del producto: "))
    
    # calcular descuento
    precio_final = calcular_descuento(precio)  
    
    print("precio con descuento:", precio_final)  
    
    total += precio_final

print("total a pagar con descuento:", total)