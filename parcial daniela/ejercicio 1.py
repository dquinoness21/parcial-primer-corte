numero = int(input("ingrese un numero entero positivo: "))
contador_primos = 0
for n in range(2, numero + 1):
    es_primo = True
    for i in range(2, n):
        if n % i == 0:
            es_primo = False
            break
    if es_primo:
        print(n)
        contador_primos += 1
print("cantidad de numeros primos encontrados:", contador_primos)