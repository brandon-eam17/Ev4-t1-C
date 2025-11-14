inventario = {
    "manzanas": 0.50,
    "bananos": 0.30,
    "uvas": 1.25,
    "peras": 0.60,
    "naranjas": 0.40,
    "sandias": 2.80,
    "melones": 2.25,
    "fresas": 2.30
}

# Productos agotados
agotados = {"uvas", "sandias", "fresas"}

def mostrar_menu():
    print("""
====== SISTEMA DE INVENTARIO ======
1. Mostrar inventario
2. Verificar disponibilidad de producto
3. Agregar producto
4. Eliminar producto
5. Mostrar productos agotados
6. Mostrar productos disponibles
7. Salir
===================================
""")

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    match opcion:

        case "1":
            print("\n--- INVENTARIO ---")
            if len(inventario) == 0:
                print("No hay productos registrados.")
            else:
                for producto, precio in inventario.items():
                    estado = "( x Agotado)" if producto in agotados else "( o Disponible)"
                    print(f"- {producto}: ${precio:.2f} {estado}")
            print("\nProductos agotados:", agotados if agotados else "Ninguno")

        case "2":
            producto = input("Ingrese el nombre del producto: ").lower()
            if producto in inventario:
                if producto in agotados:
                    print(f"{producto} está AGOTADO.")
                else:
                    print(f"{producto} está disponible. Precio: ${inventario[producto]:.2f}")
            else:
                print("El producto NO existe en el inventario.")

        case "3":
            producto = input("Nombre del nuevo producto: ").lower()
            if producto in inventario:
                print("Ese producto ya existe.")
                break
            try:
                precio = float(input("Ingrese el precio del producto: "))
            except ValueError:
                print("Error: el precio debe ser un número.")
                break
            inventario[producto] = precio
            print(f"Producto '{producto}' agregado exitosamente.")

        case "4":
            producto = input("Producto a eliminar: ").lower()
            if producto in inventario:
                del inventario[producto]
                if producto in agotados:
                    agotados.remove(producto)
                print(f"Producto '{producto}' eliminado del inventario.")
            else:
                print("Ese producto no existe.")

        case "5":
            print("\n--- PRODUCTOS AGOTADOS ---")
            if len(agotados) == 0:
                print("No hay productos agotados.")
            else:
                print(agotados)

        case "6":
            disponibles = {prod for prod in inventario if prod not in agotados}
            print("\n--- PRODUCTOS DISPONIBLES ---")
            if len(disponibles) == 0:
                print("No hay productos disponibles.")
            else:
                for prod in disponibles:
                    print(f"- {prod}: ${inventario[prod]:.2f}")
            print(f"\nTotal disponibles: {len(disponibles)}")

        case "7":
            print("Saliendo del sistema...")
            break

        case _:
            print("Opción inválida, intente nuevamente.")
