
# PROBLEMA 3: SISTEMA DE CONTROL DE INVENTARIO
# Fundamentos de Programación - Fase 5
#Nombre del estudiante: Jonathan Rojas Acosta
#Grupo:213022_782
#Programa: Ingenieria de sistemas 
#Codigo fuente: Autoria Propia

# R1. Matriz con los datos de cinco artículos
inventario = [
    ["A001", "Arroz", 12, 20],
    ["A002", "Aceite", 25, 15],
    ["A003", "Leche", 4, 10],
    ["A004", "Pasta", 8, 8],
    ["A005", "Atun", 3, 12]
]

# R3, R4 y R5. Funcion para calcular la cantidad a solicitar
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# R2 y R6. Recorrer los articulos y mostrar los resultados
print("======================================")
print("       SISTEMA DE CONTROL DE INVENTARIO")
print("======================================")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad_a_pedir(
        stock_actual, stock_minimo
    )

    print("--------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

print("--------------------------------------")
print("Proceso de inventario finalizado.")
