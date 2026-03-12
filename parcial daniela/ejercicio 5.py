estudiantes = []
while True:
    nombre = input("ingrese el nombre del estudiante (o 'fin' para terminar): ")
    if nombre.lower() == "fin":
        break
    nota = float(input("ingrese la nota del estudiante: "))
    estudiante = {
        "nombre": nombre,
        "nota": nota
    }
    estudiantes.append(estudiante)

def promedio_notas(estudiantes):
    suma = 0
    for e in estudiantes:
        suma += e["nota"]
    return suma / len(estudiantes)

def mejor_estudiante(estudiantes):
    mejor = estudiantes[0]
    for e in estudiantes:
        if e["nota"] > mejor["nota"]:
            mejor = e
    return mejor

def peor_estudiante(estudiantes):
    peor = estudiantes[0]
    for e in estudiantes:
        if e["nota"] < peor["nota"]:
            peor = e
    return peor

print("\n--- REPORTE FINAL ---")
print("numero de estudiantes:", len(estudiantes))
print("promedio de notas:", promedio_notas(estudiantes))
mejor = mejor_estudiante(estudiantes)
print("mejor estudiante:", mejor["nombre"], "-", mejor["nota"])
peor = peor_estudiante(estudiantes)
print("peor estudiante:", peor["nombre"], "-", peor["nota"])

estudiantes_ordenados = sorted(estudiantes, key=lambda x: x["nota"])
print("\nEstudiantes ordenados por nota:")
for e in estudiantes_ordenados:
    print(e["nombre"], "-", e["nota"])
