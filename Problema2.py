def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    else:
        return precio_base

menu_restaurante = [
    ["Bandeja Paisa", "Platos Fuertes", 35000],
    ["Limonada de Coco", "Bebidas", 12000],
    ["Churrasco", "Platos Fuertes", 45000],
    ["Brownie con Helado", "Postres", 15000],
    ["Salmon a la Plancha", "Platos Fuertes", 42000],
    ["Empanadas (x3)", "Entradas", 10000]
]

CATEGORIA_OBJETIVO = "Platos Fuertes"
UMBRAL_PRECIO = 38000

print("-------------------------------------------------------------------------")
print(" MENU DEL RESTAURANTE | Promo 15% en:", CATEGORIA_OBJETIVO, "> $", UMBRAL_PRECIO)
print("-------------------------------------------------------------------------")

for producto in menu_restaurante:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

    print("Producto:", nombre, "| Precio Base: $", precio_base, "| Precio Final: $", precio_final)

input("\nPresiona ENTER para cerrar...")