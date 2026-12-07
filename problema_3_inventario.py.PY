"""Módulo de evaluación final POA - Fase 5 (Problema 3).

Determina qué artículos de una matriz de inventario requieren
reabastecimiento y calcula la cantidad exacta a solicitar.
"""

# Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
MATRIZ_INVENTARIO = [
    ["ART-01", "Teclado Mecánico", 8, 15],
    ["ART-02", "Mouse Inalámbrico", 20, 20],
    ["ART-03", "Monitor 24 pulgadas", 4, 10],
    ["ART-04", "Diadema USB", 12, 8],
    ["ART-05", "Cámara Web HD", 3, 12],
]


def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """Calcula la cantidad exacta a pedir según el stock actual y mínimo.

    Args:
        stock_actual (int): Unidades disponibles en inventario.
        stock_minimo (int): Unidades mínimas requeridas.

    Returns:
        int: Cantidad exacta a solicitar (0 si no requiere reabastecimiento).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(inventario):
    """Recorre la matriz de inventario e imprime la cantidad a pedir por artículo.

    Args:
        inventario (list[list]): Matriz con datos de los artículos.
    """
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)

        if cantidad_pedir > 0:
            estado = f"Pedir {cantidad_pedir} unidades"
        else:
            estado = "Pedir 0 unidades (Stock suficiente)"

        print(f"[{codigo}] {nombre}: {estado}")


if __name__ == "__main__":
    generar_reporte_reabastecimiento(MATRIZ_INVENTARIO)