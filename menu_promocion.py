# Programa: Gestión de precios de menú con promoción
# Autor: Tutor de programación
# Descripción: Aplica un 15% de descuento a productos que cumplan condiciones

def calcular_precio_final(nombre, categoria, precio_base, categoria_objetivo, umbral):
    """
    Función que calcula el precio final de un producto.
    Aplica 15% de descuento si:
    - La categoría coincide con la categoría objetivo
    - El precio base es mayor al umbral
    """
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


def main():
    # Matriz de productos: [Nombre, Categoría, Precio Base]
    menu = [
        ["Hamburguesa", "Comida Rápida", 18000],
        ["Pizza", "Comida Rápida", 22000],
        ["Ensalada", "Saludable", 15000],
        ["Jugo Natural", "Bebida", 8000],
        ["Café", "Bebida", 5000],
        ["Salmón", "Gourmet", 35000]
    ]

    print("=== SISTEMA DE PROMOCIÓN DEL MENÚ ===")

    try:
        categoria_objetivo = input("Ingrese la categoría para aplicar descuento: ")
        umbral = float(input("Ingrese el precio mínimo (umbral) para aplicar descuento: "))

        print("\n--- RESULTADOS ---")

        for producto in menu:
            nombre, categoria, precio_base = producto
            precio_final = calcular_precio_final(
                nombre, categoria, precio_base, categoria_objetivo, umbral
            )

            print(f"Producto: {nombre}")
            print(f"Categoría: {categoria}")
            print(f"Precio Base: ${precio_base:,.0f}")
            print(f"Precio Final: ${precio_final:,.0f}")
            print("-" * 40)

    except ValueError:
        print("Error: Debe ingresar un valor numérico válido para el umbral.")


# Ejecutar programa
if __name__ == "__main__":
    main()
