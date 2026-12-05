# Problema: Control de Inventario y Reabastecimiento
# Nombre: Juan Sebastian Patiño Fonseca
# Grupo: 213022_433
# Programa: Fundamentos de programación
#Código Fuente: Autoría propia

# Matriz con la información de los artículos:
# [Código, Nombre, Stock actual, Stock mínimo requerido]

inventario = [
    [101, "Aceite 10W-40", 8, 15],
    [102, "Filtro de aceite", 20, 10],
    [103, "Bujías", 4, 12],
    [104, "Pastillas de freno", 6, 10],
    [105, "Filtro de aire", 15, 15]
]


# Función para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(inventario):

    pedidos = []

    for articulo in inventario:

        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        if stock_actual < stock_minimo:
            cantidad_pedir = stock_minimo - stock_actual
        else:
            cantidad_pedir = 0

        pedidos.append([nombre, cantidad_pedir])

    return pedidos


# Programa principal
print("================================")
print("SISTEMA DE CONTROL DE INVENTARIO")
print("================================")

resultado = calcular_reabastecimiento(inventario)

print("\nLISTA DE REABASTECIMIENTO")
print("-------------------------")

for articulo in resultado:

    nombre = articulo[0]
    cantidad = articulo[1]

    print(f"Articulo: {nombre} | Cantidad a pedir: {cantidad}")

print("--------------------------------------------------")
print("Proceso finalizado.")