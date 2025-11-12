# PARTE I – BÚSQUEDA SECUENCIAL
def busqueda_secuencial(lista, elemento):
    """
    Busca un elemento en una lista usando búsqueda secuencial.
    Retorna la posición si lo encuentra, o -1 si no está.
    """
    for i in range(len(lista)):
        if lista[i].lower() == elemento.lower():
            return i
    return -1


# Ejercicio 1: Verificar asistencia en lista
nombres = ["Ana", "Carlos", "Beatriz", "David", "Elena"]
nombreBuscado = input("Ingrese el nombre del estudiante para verificar asistencia: ")

pos = busqueda_secuencial(nombres, nombreBuscado)
if pos != -1:
    print(f"{nombreBuscado} está en la lista (posición {pos}).")
else:
    print(f"{nombreBuscado} no está en la lista.")


# Ejercicio 2: Revisar si un producto está agotado
agotados = ["Arroz", "Aceite", "Azúcar", "Sal"]
producto = input("\nIngrese el nombre del producto a verificar: ")

pos = busqueda_secuencial(agotados, producto)
if pos != -1:
    print(f"{producto} está agotado (posición {pos}).")
else:
    print(f"{producto} está disponible.")


# PARTE II – BÚSQUEDA BINARIA

def busqueda_binaria(lista, elemento):
    """
    Aplica búsqueda binaria en una lista ordenada.
    Retorna la posición si encuentra el elemento, o -1 si no está.
    """
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2
        if lista[medio] == elemento:
            return medio
        elif lista[medio] < elemento:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1


# Ejercicio 1: Buscar calificación específica
notas = [50, 60, 70, 80, 90, 100]
notaBuscada = int(input("\nIngrese la calificación a buscar: "))

pos = busqueda_binaria(notas, notaBuscada)
if pos != -1:
    print(f"La calificación {notaBuscada} fue encontrada en la posición {pos}.")
else:
    print(f"La calificación {notaBuscada} no se encuentra registrada.")


# Ejercicio 2: Validación de código de descuento
codigosDescuento = [1001, 1010, 1050, 1100, 1200, 1500]
codigo = int(input("\nIngrese su código de descuento: "))

pos = busqueda_binaria(codigosDescuento, codigo)
if pos != -1:
    print(f"El código {codigo} es válido.")
else:
    print(f"El código {codigo} no existe o no es válido.")



# PARTE III – BÚSQUEDA EXTERNA (SIMULADA)

def busqueda_externa_simulada(lista, elemento):
    """
    Simula una búsqueda externa (como si los datos estuvieran en disco).
    Utiliza búsqueda secuencial en una lista muy grande.
    """
    for i in range(len(lista)):
        if lista[i] == elemento:
            return i
    return -1


# Ejercicio 1: Verificar existencia de un cliente en registro masivo
# Simulamos una base de datos de 1000 cédulas (numéricas)
import random

cedulas = [random.randint(10000000000, 99999999999) for _ in range(1000)]
cedulaBuscada = int(input("\nIngrese el número de cédula a buscar: "))

pos = busqueda_externa_simulada(cedulas, cedulaBuscada)
if pos != -1:
    print(f"Cédula encontrada en la posición {pos}.")
else:
    print(f"Cédula no encontrada en el registro.")
