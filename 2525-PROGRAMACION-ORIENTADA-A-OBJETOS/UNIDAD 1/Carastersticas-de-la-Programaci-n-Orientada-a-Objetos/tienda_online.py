# tienda_online.py
# Este archivo modela una tienda en línea simple usando POO.
# Incluye clases para Producto, Carrito y Cliente, con herencia y polimorfismo.

class Producto:
    """
    Clase base para productos en la tienda.
    Atributos: nombre, precio_base.
    Método: calcular_precio() (puede ser sobrescrito en subclases).
    """
    def __init__(self, nombre, precio_base):
        self.nombre = nombre  # Atributo público: nombre del producto
        self.precio_base = precio_base  # Atributo público: precio base

    def calcular_precio(self):
        """Método para calcular el precio final. En la clase base, es el precio base."""
        return self.precio_base

class LibroProducto(Producto):
    """
    Subclase de Producto para libros, con descuento adicional.
    Atributos heredados + descuento (porcentaje).
    Sobrescribe calcular_precio() para aplicar descuento.
    """
    def __init__(self, nombre, precio_base, descuento=0.1):
        super().__init__(nombre, precio_base)  # Llama al constructor de la clase base
        self.descuento = descuento  # Atributo específico: descuento (10% por defecto)

    def calcular_precio(self):
        """Sobrescribe el método para aplicar descuento. Demuestra polimorfismo."""
        return self.precio_base * (1 - self.descuento)

class Carrito:
    """
    Clase que representa un carrito de compras.
    Atributos: productos (lista de objetos Producto).
    Métodos: agregar_producto(), calcular_total().
    """
    def __init__(self):
        self.productos = []  # Lista de productos en el carrito

    def agregar_producto(self, producto):
        """Método para agregar un producto al carrito."""
        self.productos.append(producto)
        print(f"Producto '{producto.nombre}' agregado al carrito.")

    def calcular_total(self):
        """Método para calcular el total del carrito, sumando precios de productos."""
        total = sum(producto.calcular_precio() for producto in self.productos)
        return total

class Cliente:
    """
    Clase que representa a un cliente.
    Atributos: nombre, carrito (objeto Carrito).
    Métodos: agregar_al_carrito(), ver_total().
    """
    def __init__(self, nombre):
        self.nombre = nombre  # Atributo público: nombre del cliente
        self.carrito = Carrito()  # Cada cliente tiene su propio carrito

    def agregar_al_carrito(self, producto):
        """Método para que el cliente agregue un producto a su carrito."""
        self.carrito.agregar_producto(producto)

    def ver_total(self):
        """Método para que el cliente vea el total de su carrito."""
        total = self.carrito.calcular_total()
        print(f"Total del carrito de {self.nombre}: ${total:.2f}")
        return total

# Ejemplo de uso (demostración de herencia, polimorfismo e interacción)
if __name__ == "__main__":
    # Crear productos (usando herencia)
    producto1 = Producto("Camiseta", 20.0)
    libro1 = LibroProducto("Python para Principiantes", 30.0)  # Con descuento automático

    # Crear cliente
    cliente1 = Cliente("Carlos López")

    # Cliente agrega productos al carrito
    cliente1.agregar_al_carrito(producto1)
    cliente1.agregar_al_carrito(libro1)

    # Ver total (demuestra polimorfismo en calcular_precio)
    cliente1.ver_total()  # Debería mostrar el precio con descuento para el libro