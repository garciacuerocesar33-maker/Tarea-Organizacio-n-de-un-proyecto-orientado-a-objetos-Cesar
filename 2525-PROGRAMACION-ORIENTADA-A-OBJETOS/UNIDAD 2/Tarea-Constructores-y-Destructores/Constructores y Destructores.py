class Estudiante:
    """
    Una clase simple para representar a un estudiante.
    El constructor inicializa los datos del estudiante.
    El destructor se activa cuando el objeto se elimina y "limpia" imprimiendo un mensaje.
    """

    def __init__(self, nombre, edad):
        """
        Constructor: Se ejecuta cuando creas un estudiante.
        Inicializa los atributos (nombre y edad).
        """
        self.nombre = nombre  # Guarda el nombre
        self.edad = edad  # Guarda la edad
        print(f"Estudiante {self.nombre} creado con {self.edad} años.")  # Mensaje para ver que se activó

    def mostrar_info(self):
        """
        Método simple para mostrar la información del estudiante.
        """
        print(f"Nombre: {self.nombre}, Edad: {self.edad}")

    def __del__(self):
        """
        Destructor: Se ejecuta cuando el objeto se elimina (por ejemplo, al final del programa).
        Hace una "limpieza" simple: imprime un mensaje de despedida.
        """
        print(f"Estudiante {self.nombre} eliminado. ¡Adiós!")

# Ejemplo de uso
if __name__ == "__main__":
    # Crear dos estudiantes (esto activa el constructor)
    estudiante1 = Estudiante("Ana", 20)
    estudiante2 = Estudiante("Carlos", 22)

    # Usar un método para mostrar info
    estudiante1.mostrar_info()
    estudiante2.mostrar_info()

    # Los destructores se activarán automáticamente al final del programa
    print("Fin del programa. Los destructores se ejecutarán ahora.")