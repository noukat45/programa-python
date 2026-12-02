# Fase 5 - Evaluación Final POA
# Problema 2: Promoción en el menú de un restaurante

# Matriz: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Hamburguesa clásica", "Platos fuertes", 22000],
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Sopa de pollo", "Entradas", 12000],
    ["Limonada de coco", "Bebidas", 9000],
    ["Jugo natural", "Bebidas", 6000],
    ["Torta de chocolate", "Postres", 11000],
    ["Flan de caramelo", "Postres", 8000],
]

# Parámetros de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000
DESCUENTO = 0.15


def calcular_precio_final(categoria, precio_base):
    """Devuelve el precio final de un producto.

    Aplica el descuento si la categoría es la objetivo
    y el precio base supera el umbral.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - DESCUENTO)
    return precio_base


def formato_precio(valor):
    return "$" + format(valor, ",.0f")


def mostrar_menu(matriz):
    porcentaje = int(DESCUENTO * 100)
    print("MENÚ CON PROMOCIÓN")
    print(f"Promo: {porcentaje}% en '{CATEGORIA_OBJETIVO}' con precio > "
          f"{formato_precio(UMBRAL_PRECIO)}")
    print("-" * 62)
    print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>16}")
    print("-" * 62)
    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre:<24}{formato_precio(precio_base):>14}"
              f"{formato_precio(precio_final):>16}")


mostrar_menu(menu)
input("\nPresiona Enter para salir...")