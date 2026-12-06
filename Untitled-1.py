"""
Fase 5 - Evaluación Final POA: Problema 2 (Menú de restaurante y promoción).
Paradigma estructurado con uso de listas/matrices, condicionales, ciclos y funciones.
"""


def calcular_precio_final(
    precio_base: float,
    categoria: str,
    categoria_objetivo: str,
    umbral_precio: float,
    porcentaje_descuento: float = 0.15,
) -> tuple[float, bool]:
    """
    Calcula el precio final de un producto si cumple con la categoría objetivo
    y supera el umbral de precio base establecido.
    Retorna (precio_final, aplico_descuento).
    """
    cumple_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    cumple_umbral = precio_base > umbral_precio

    if cumple_categoria and cumple_umbral:
        precio_final = precio_base * (1 - porcentaje_descuento)
        return round(precio_final, 2), True

    return round(precio_base, 2), False


def mostrar_reporte_menu(
    menu: list[list],
    categoria_objetivo: str,
    umbral_precio: float,
) -> None:
    """Recorre la matriz del menú y muestra el informe de precios."""
    print("=" * 72)
    print(
        f"REPORTE DE PROMOCIÓN | Categoría: '{categoria_objetivo}' | "
        f"Umbral: > ${umbral_precio:,.2f} | Descuento: 15%"
    )
    print("=" * 72)
    print(f"{'Producto':<22} {'Categoría':<14} {'Base':>12} {'Final':>12} {'Promo'}")
    print("-" * 72)

    for fila in menu:
        nombre_producto = fila[0]
        categoria = fila[1]
        precio_base = float(fila[2])

        precio_final, aplico_promo = calcular_precio_final(
            precio_base=precio_base,
            categoria=categoria,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
        )
        estado_promo = "15% OFF" if aplico_promo else "No"

        print(
            f"{nombre_producto:<22} {categoria:<14} "
            f"${precio_base:>11,.2f} ${precio_final:>11,.2f} {estado_promo}"
        )

    print("=" * 72)


def main() -> None:
    # Matriz con al menos 6 productos en diferentes categorías:
    # [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Lomo al trapo", "Platos Fuertes", 48000],
        ["Cazuela de mariscos", "Platos Fuertes", 32000],
        ["Jugo natural en agua", "Bebidas", 7000],
        ["Limonada de coco", "Bebidas", 14000],
        ["Tiramisú clásico", "Postres", 16000],
        ["Empanadas x4", "Entradas", 12000],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 35000.0

    mostrar_reporte_menu(menu_restaurante, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()