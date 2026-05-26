# ============================================
# AUDITORÍA DE INVENTARIO
# Fase 5 - Evaluación Final POA
# ============================================

# Matriz de artículos
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 12, 10],
    [103, "Monitor", 3, 8],
    [104, "USB", 20, 15],
    [105, "Impresora", 2, 5]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Encabezado
print("===================================")
print("   LISTA DE PEDIDOS DE INVENTARIO")
print("===================================")

# Recorrer matriz
for articulo in inventario:
    
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    print("-----------------------------------")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)

print("-----------------------------------")
print("Fin de la auditoría")