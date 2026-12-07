
# Problema 5 - Fase 5
# Fundamentos de Programación - UNAD

# Matriz con los nombres de los recursos y las horas trabajadas
recursos = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 8, 8, 8, 8, 9],
    ["Pedro", 7, 8, 7, 8, 8],
    ["Laura", 9, 9, 9, 9, 9]
]


# Funcion para calcular el total de horas semanales
def calcular_horas(recurso):
    total = 0

    for hora in recurso[1:]:
        total += hora

    return total


# Funcion para clasificar la jornada laboral
def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


# Programa principal
print("==========================================")
print("   CONTROL DE HORAS TRABAJADAS")
print("==========================================")

for recurso in recursos:
    nombre = recurso[0]

    total = calcular_horas(recurso)

    clasificacion = clasificar_jornada(total)

    print("------------------------------------------")
    print("Nombre:", nombre)
    print("Total de horas semanales:", total)
    print("Clasificacion:", clasificacion)

print("==========================================")
print("       FIN DEL PROGRAMA")
print("==========================================")
