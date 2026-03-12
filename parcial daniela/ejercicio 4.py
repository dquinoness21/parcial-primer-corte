while True:
    try:
        num1 = int(input("ingrese el primer numero entero: "))
        num2 = int(input("ingrese el segundo numero entero: "))

        resultado = num1 / num2
        print("resultado de la división:", resultado)

        break  

    except ValueError:
        print("error: Debe ingresar números enteros")

    except ZeroDivisionError:
        print("error: No se puede dividir entre cero")