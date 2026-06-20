def cInforme(productos):
    pedidos_urgentes = []
    valor_total = 0
    productos_ingresados = []

    for producto in productos:
        nombre = producto["nombre"]
        cantidad = producto["cantidad"]
        precio = producto["precio"]

        if cantidad < 5:
            pedidos_urgentes.append(nombre)

        valor_total += cantidad * precio

        categoria = "Premium" if precio > 100 else "Regular"

        productos_ingresados.append({
            "nombre": nombre,
            "cantidad": cantidad,
            "precio": precio,
            "categoria": categoria
        })

    return {
        "pedidos_urgentes": pedidos_urgentes,
        "valor_total": valor_total,
        "productos": productos_ingresados
    }


def pedir_productos():
    productos = []
    cantidad_productos = int(input("Cuantos productos desea ingresar? "))

    for i in range(cantidad_productos):
        print(f"\nProducto {i + 1}")
        nombre = input("Nombre: ")
        cantidad = int(input("Cantidad en stock: "))
        precio = float(input("Precio unitario: "))

        productos.append({
            "nombre": nombre,
            "cantidad": cantidad,
            "precio": precio
        })

    return productos


productos = pedir_productos()
informe = cInforme(productos)

print("Productos con poco stock:")
for producto in informe["pedidos_urgentes"]:
    print("-", producto)

print("\nValor total del inventario:", informe["valor_total"])

print("\nProductos procesados:")
for producto in informe["productos"]:
    print(producto)