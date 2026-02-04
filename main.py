#funciones para interfaz de consola:

from clases.inventario import Inventario
from clases.mascota import Gato, Perro
from clases.cliente import Cliente
from clases.producto import Producto
from clases.venta import Venta

def registrar_mascota():
    tipo = input("Ingrese el tipo de mascota (Perro/Gato): ").strip().lower()
    nombre = input("Ingrese el nombre de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    salud = input("Ingrese el estado de salud de la mascota: ")
    precio = float(input("Ingrese el precio de la mascota: "))

    if tipo == "perro":
        raza = input("Ingrese la raza del perro: ")
        nivel_de_energia = input("Ingrese el nivel de energía del perro: ")
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)
    elif tipo == "gato":
        raza = input("Ingrese la raza del gato: ")
        independencia = input("Ingrese el nivel de independencia del gato: ")
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no válido.")
        return None
    return mascota

def registrar_cliente():
    nombre = input("Ingrese el nombre del cliente: ")
    direccion = input("Ingrese la dirección del cliente: ")
    telefono = input("Ingrese el teléfono del cliente: ")
    cliente = Cliente(nombre, direccion, telefono)
    return cliente

def registrar_producto():
    nombre = input("Ingrese el nombre del producto: ")
    categoria = input("Ingrese la categoría del producto: ")
    cantidad = int(input("Ingrese la cantidad del producto: "))
    precio = float(input("Ingrese el precio del producto: "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto

def registrar_venta(clientes, inventario):
    nombre_cliente = input("Ingrese el nombre del cliente para la venta: ")
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if cliente is None:
        print("Cliente no encontrado.")
        return
    
    productos = []

    while True:
        nombre_producto = input("Ingrese el nombre del producto a vender (vacío para finalizar): ")
        if not nombre_producto:
            break 
        producto = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None)
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrado en el inventario.")
    
    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("La venta se ha registrado exitosamente.")
    else:
        print("No se han agregado productos a la venta.")

def mostrar_menu():
    print("\n=== Menú de la Tienda de Mascotas ===")
    print("1. Registrar Mascota")
    print("2. Registrar Cliente")
    print("3. Registrar Producto")
    print("4. Registrar Venta")
    print("5. Mostrar información acerca de una mascota")
    print("6. Mostrar información acerca de una cliente")
    print("7. Mostrar información acerca de un producto")
    print("8. Generar alerta de inventario")
    print("9. Salir")

def main():
    mascotas = []
    clientes = [] 
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print ("Mascota registrada exitosamente.")
        elif opcion == "2":
            cliente = registrar_cliente()
            clientes.append(cliente)
            print("Cliente registrado exitosamente.")
        elif opcion == "3":
            producto = inventario.registrar_producto()
            if producto:
                print("Producto registrado exitosamente.")
        elif opcion == "4":
            registrar_venta(clientes, inventario)
        elif opcion == "5":
            nombre_mascota = input("Ingrese el nombre de la mascota a buscar: ")
            mascota_encontrada = next((m for m in mascotas if m.nombre == nombre_mascota), None)
            if mascota_encontrada:
                print(mascota_encontrada.mostrar_informacion())
            else:
                print("Mascota no encontrada.")
                    
        elif opcion == "6":
            nombre_cliente = input("Ingrese el nombre del cliente a buscar: ")
            cliente_encontrado = next((c for c in clientes if c.nombre == nombre_cliente), None)
            if cliente_encontrado:
                print(cliente_encontrado.mostrar_informacion())
            else:
                print("Cliente no encontrado.")    
        elif opcion == "7":
            nombre_producto = input("Ingrese el nombre del producto a buscar: ")
            producto_encontrado = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None)
            if producto_encontrado:
                print(producto_encontrado.mostrar_informacion())
            else:
                print("Producto no encontrado.")
        
        elif opcion == "8":
            umbral_minimo = int(input("Ingrese el umbral mínimo para generar alertas de inventario: ")) 
            print(inventario.generar_alerta(umbral_minimo))
        elif opcion == "9":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    main()