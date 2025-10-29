import csv
import os

ARCHIVO = "productos.csv"
CAMPOS = ["nombre", "precio"]

def inicializar_archivo():
    if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
            escritor = csv.DictWriter(f, fieldnames=CAMPOS)
            escritor.writeheader()

def leer_productos():
    productos = []
    with open(ARCHIVO, "r", newline="", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            productos.append({"nombre": fila["nombre"], "precio": float(fila["precio"])})
    return productos

def guardar_productos(productos):
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(productos)

def es_precio_valido(precio_str):
    precio_str = precio_str.strip()
    
    if not precio_str.replace(".", "", 1).isdigit():
        print("Error: El precio debe ser un valor numérico.")
        return False, 0
    
    precio = float(precio_str)
    if precio <= 0:
        print("Error: El precio debe ser positivo (mayor que 0).")
        return False, 0
        
    return True, precio

def mostrar_productos():
    productos = leer_productos()
    if not productos:
        print("\nNo hay productos registrados.\n")
    else:
        total = 0.0
        print("\n====== LISTA DE PRODUCTOS ======")
        for p in productos:
            print(f"Producto: {p['nombre']} - Precio: ${p['precio']:.2f}")
            total += p["precio"]
        print("--------------------------------")
        print(f"Total acumulado: ${total:.2f}\n")

def agregar_producto():
    print("\n--- Agregar Nuevo Producto ---")
    nombre = input("Ingrese el nombre del producto: ").strip()

    if not nombre:
        print("Error: El nombre del producto no puede estar vacío.\n")
        return
    if nombre.isdigit():
        print("Error: El nombre del producto no puede ser solo números.\n")
        return

    precio_str = input("Ingrese el precio del producto: ").strip()
    es_valido, precio = es_precio_valido(precio_str)

    if es_valido:
        with open(ARCHIVO, "a", newline="", encoding="utf-8") as f:
            escritor = csv.DictWriter(f, fieldnames=CAMPOS)
            escritor.writerow({"nombre": nombre, "precio": precio})
        print(f"Producto '{nombre}' agregado correctamente.\n")

def editar_producto():
    print("\n--- Editar Precio de Producto ---")
    nombre_buscar = input("Ingrese el nombre del producto a editar: ").strip()
    
    productos = leer_productos()
    encontrado = False
    producto_modificado = False

    for p in productos:
        if p["nombre"].lower() == nombre_buscar.lower():
            encontrado = True
            print(f"Producto encontrado. Precio actual: ${p['precio']:.2f}")
            nuevo_precio_str = input("Ingrese el nuevo precio: ").strip()
            
            es_valido, nuevo_precio = es_precio_valido(nuevo_precio_str)
            
            if es_valido:
                p["precio"] = nuevo_precio
                producto_modificado = True
            
            break

    if not encontrado:
        print("Error: Producto no encontrado.\n")
    elif producto_modificado:
        guardar_productos(productos)
        print("Precio actualizado correctamente.\n")
    else:
        print("La actualización fue cancelada (precio inválido).\n")


def eliminar_producto():
    print("\n--- Eliminar Producto ---")
    nombre_buscar = input("Ingrese el nombre del producto a eliminar: ").strip()
    
    productos = leer_productos()
    
    nuevos_productos = [p for p in productos if p["nombre"].lower() != nombre_buscar.lower()]

    if len(nuevos_productos) == len(productos):
        print("Error: Producto no encontrado.\n")
    else:
        guardar_productos(nuevos_productos)
        print(f"Producto '{nombre_buscar}' eliminado correctamente.\n")

def menu():
    inicializar_archivo()
    opcion = ""

    while opcion != "5":
        print("="*40)
        print(" MENU DE PRODUCTOS ".center(40, "="))
        print("1. Mostrar productos")
        print("2. Agregar producto")
        print("3. Editar precio de producto")
        print("4. Eliminar producto")
        print("5. Salir")
        print("="*40)
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            agregar_producto()
        elif opcion == "3":
            editar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            print("\nSaliendo del programa...")
        else:
            print("\nOpción inválida. Intente nuevamente.\n")

if __name__ == "__main__":
    menu()