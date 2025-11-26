estudiantes = []

# Agregar estudiantes
def agregar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")
    edad = int(input("Ingrese la edad del estudiante: "))
    
    materias = []
    for i in range(4):
        materia = input(f"Ingrese el nombre de la materia {i+1}: ")
        calificacion = float(input(f"Ingrese la calificación de {materia}: "))
        materias.append({'materia': materia, 'calificacion': calificacion})
    
    estudiante = {
        'nombre': nombre,
        'edad': edad,
        'calificaciones': materias
    }
    estudiantes.append(estudiante)
    print(f"Estudiante {nombre} agregado correctamente.\n")

# Eliminar estudiantes por nombre
def eliminar_estudiante():
    nombre = input("Ingrese el nombre del estudiante a eliminar: ")
    global estudiantes
    estudiantes = [e for e in estudiantes if e['nombre'] != nombre]
    print(f"Estudiante {nombre} eliminado (si existía).\n")

# Calcular el promedio de calificaciones por nombre
def promedio_estudiante():
    nombre = input("Ingrese el nombre del estudiante para calcular su promedio: ")
    for e in estudiantes:
        if e['nombre'] == nombre:
            calificaciones = [m['calificacion'] for m in e['calificaciones']]
            promedio = sum(calificaciones) / len(calificaciones)
            print(f"El promedio de {nombre} es: {promedio:.2f}\n")
            return
    print(f"No se encontró al estudiante {nombre}.\n")

while True:
    print("=== MENÚ PRINCIPAL ===")
    print("1. Agregar estudiante")
    print("2. Eliminar estudiante")
    print("3. Calcular promedio")
    print("4. Mostrar lista de estudiantes")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        agregar_estudiante()
    elif opcion == "2":
        eliminar_estudiante()
    elif opcion == "3":
        promedio_estudiante()
    elif opcion == "4":
        print("Lista de estudiantes:")
        for e in estudiantes:
            print(e)
        print()
    elif opcion == "5":
        print("Programa finalizado.")
        break
    else:
        print("Opción no válida. Intente de nuevo.\n")