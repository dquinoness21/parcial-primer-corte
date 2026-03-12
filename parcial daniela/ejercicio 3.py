def analizar_texto(*args, **kwargs):
    v = 0
    l = 0
    for t in args:
        if kwargs.get("vocales"):
            for c in t.lower():
                if c in "aeiou":
                    v += 1
        if kwargs.get("letras"):
            for c in t:
                if c != " ": 
                    l += 1
    if kwargs.get("vocales"):
        print("total de vocales:", v)
    if kwargs.get("letras"):
        print("total de letras:", l)

t1 = input("ingresa un texto: ")
t2 = input("ingresa otro texto: ")
op = input("contar (vocales/letras): ")

if op == "vocales":
    analizar_texto(t1, t2, vocales=True)
else:
    analizar_texto(t1, t2, letras=True)