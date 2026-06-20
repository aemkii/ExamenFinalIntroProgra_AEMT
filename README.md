 Ejercicio 1: Informe de inventario

## Codigo en Python

El archivo `inventario.py` permite ingresar productos por teclado y luego usa una funcion llamada `generar_informe`, que recibe la lista de productos y:

- Agrega a `pedidos_urgentes` los productos con cantidad menor a 5.
- Calcula el valor total del inventario multiplicando cantidad por precio.
- Marca como `Premium` los productos con precio mayor a 100.

## Diagrama de flujo

```mermaid
flowchart TD
    A[Inicio] --> B[Recibir lista de productos]
    B --> C[Crear pedidos_urgentes vacia]
    C --> D[Inicializar valor_total en 0]
    D --> E{Hay productos por procesar?}
    E -- Si --> F[Leer nombre, cantidad y precio]
    F --> G{Cantidad menor a 5?}
    G -- Si --> H[Agregar producto a pedidos_urgentes]
    G -- No --> I[Continuar]
    H --> J[Calcular cantidad por precio]
    I --> J
    J --> K[Sumar al valor_total]
    K --> L{Precio mayor a 100?}
    L -- Si --> M[Marcar producto como Premium]
    L -- No --> N[Marcar producto como Regular]
    M --> E
    N --> E
    E -- No --> O[Mostrar pedidos urgentes, valor total y productos procesados]
    O --> P[Fin]
```

## Ejemplo de salida esperada

```text
Cuantos productos desea ingresar? 4

Producto 1
Nombre: Teclado
Cantidad en stock: 10
Precio unitario: 75

Producto 2
Nombre: Monitor
Cantidad en stock: 3
Precio unitario: 150

Producto 3
Nombre: Mouse
Cantidad en stock: 4
Precio unitario: 40

Producto 4
Nombre: Laptop
Cantidad en stock: 2
Precio unitario: 850

Productos con poco stock:
- Monitor
- Mouse
- Laptop

Valor total del inventario: 3060

Productos procesados:
{'nombre': 'Teclado', 'cantidad': 10, 'precio': 75, 'categoria': 'Regular'}
{'nombre': 'Monitor', 'cantidad': 3, 'precio': 150, 'categoria': 'Premium'}
{'nombre': 'Mouse', 'cantidad': 4, 'precio': 40, 'categoria': 'Regular'}
{'nombre': 'Laptop', 'cantidad': 2, 'precio': 850, 'categoria': 'Premium'}
```
# ExamenFinalIntroProgra_AEMT
