# biblioteca.py
# Este archivo modela un sistema simple de biblioteca usando POO.
# Incluye clases para Libro, Usuario y Prestamo, demostrando encapsulación y métodos para interactuar.

class Libro:
    """
    Clase que representa un libro en la biblioteca.
    Atributos: título, autor, disponible (booleano para saber si está disponible).
    Métodos: prestar() para marcar como no disponible, devolver() para marcar como disponible.
    """
    def __init__(self, titulo, autor):
        self.titulo = titulo  # Atributo público: título del libro
        self.autor = autor    # Atributo público: autor del libro
        self.disponible = True  # Atributo privado (encapsulado): indica si el libro está disponible

    def prestar(self):
        """Método para prestar el libro. Cambia el estado a no disponible si está disponible."""
        if self.disponible:
            self.disponible = False
            print(f"El libro '{self.titulo}' ha sido prestado.")
        else:
            print(f"El libro '{self.titulo}' no está disponible.")

    def devolver(self):
        """Método para devolver el libro. Cambia el estado a disponible."""
        self.disponible = True
        print(f"El libro '{self.titulo}' ha sido devuelto.")

class Usuario:
    """
    Clase que representa a un usuario de la biblioteca.
    Atributos: nombre, libros_prestados (lista de libros prestados).
    Métodos: prestar_libro() para agregar un libro a la lista, devolver_libro() para quitarlo.
    """
    def __init__(self, nombre):
        self.nombre = nombre  # Atributo público: nombre del usuario
        self.libros_prestados = []  # Lista para almacenar libros prestados

    def prestar_libro(self, libro):
        """Método para que el usuario preste un libro. Interactúa con el objeto Libro."""
        if libro.disponible:
            libro.prestar()
            self.libros_prestados.append(libro)
        else:
            print(f"{self.nombre} no puede prestar '{libro.titulo}' porque no está disponible.")

    def devolver_libro(self, libro):
        """Método para que el usuario devuelva un libro. Interactúa con el objeto Libro."""
        if libro in self.libros_prestados:
            libro.devolver()
            self.libros_prestados.remove(libro)
        else:
            print(f"{self.nombre} no tiene prestado '{libro.titulo}'.")

# Ejemplo de uso (demostración de interacción entre objetos)
if __name__ == "__main__":
    # Crear objetos
    libro1 = Libro("1984", "George Orwell")
    libro2 = Libro("To Kill a Mockingbird", "Harper Lee")
    usuario1 = Usuario("Ana García")

    # Usuario presta libros
    usuario1.prestar_libro(libro1)  # Debería funcionar
    usuario1.prestar_libro(libro1)  # Debería fallar porque ya no está disponible

    # Usuario devuelve un libro
    usuario1.devolver_libro(libro1)  # Debería funcionar

    # Mostrar libros prestados
    print(f"Libros prestados por {usuario1.nombre}: {[libro.titulo for libro in usuario1.libros_prestados]}")