
# Programa: Calculo de horas trabajadas
# Problema 5 - Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Universidad Nacional Abierta y a Distancia - UNAD

# Matriz con los datos de los recursos
# Formato: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]

recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 9, 9, 9],
    ["Laura", 7, 7, 8, 8, 8],
    ["Pedro", 8, 8, 8, 8, 9]
]


# Funcion para calcular las horas y clasificar la jornada laboral
def calcular_jornada(recurso):

    # Sumar las horas trabajadas durante la semana
    total_horas = sum(recurso[1:6])

    # Clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar el informe de resultados
print("==============================================")
print("   INFORME DE HORAS TRABAJADAS SEMANALES")
print("==============================================")

# Recorrer la matriz para procesar cada recurso
for recurso in recursos:

    total, jornada = calcular_jornada(recurso)

    print("----------------------------------------------")
    print("Nombre del recurso:", recurso[0])
    print("Total de horas trabajadas:", total)
    print("Clasificacion de la jornada:", jornada)

print("----------------------------------------------")
print("Fin del informe")
print("==============================================")
