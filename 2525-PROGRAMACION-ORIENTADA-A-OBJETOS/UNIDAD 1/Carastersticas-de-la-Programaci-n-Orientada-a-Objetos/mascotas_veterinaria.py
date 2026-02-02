# mascotas_veterinaria.py
# Este archivo modela un sistema simple de veterinaria usando POO.
# Incluye clases para Mascota y Veterinaria, con atributos y métodos para interactuar.

class Mascota:
    """
    Clase que representa una mascota.
    Atributos: nombre, especie, visitas (lista de fechas de visita).
    Métodos: agregar_visita() para añadir una fecha a la lista.
    """
    def __init__(self, nombre, especie):
        self.nombre = nombre  # Atributo público: nombre de la mascota
        self.especie = especie  # Atributo público: especie (e.g., perro, gato)
        self.visitas = []  # Lista para almacenar fechas de visitas

    def agregar_visita(self, fecha):
        """Método para agregar una fecha de visita a la lista."""
        self.visitas.append(fecha)
        print(f"Visita agregada para {self.nombre} el {fecha}.")

class Veterinaria:
    """
    Clase que representa la veterinaria.
    Atributos: nombre, mascotas (lista de objetos Mascota).
    Métodos: registrar_mascota(), mostrar_visitas().
    """
    def __init__(self, nombre):
        self.nombre = nombre  # Atributo público: nombre de la veterinaria
        self.mascotas = []  # Lista de mascotas registradas

    def registrar_mascota(self, mascota):
        """Método para registrar una mascota en la veterinaria."""
        self.mascotas.append(mascota)
        print(f"Mascota '{mascota.nombre}' registrada en {self.nombre}.")

    def mostrar_visitas(self, nombre_mascota):
        """Método para mostrar las visitas de una mascota específica."""
        for mascota in self.mascotas:
            if mascota.nombre == nombre_mascota:
                print(f"Visitas de {mascota.nombre} ({mascota.especie}): {mascota.visitas}")
                return
        print(f"Mascota '{nombre_mascota}' no encontrada.")

# Ejemplo de uso (demostración de interacción entre objetos)
if __name__ == "__main__":
    # Crear veterinaria
    vet = Veterinaria("VetAmigos")

    # Crear mascotas
    mascota1 = Mascota("Rex", "perro")
    mascota2 = Mascota("Miau", "gato")

    # Registrar mascotas
    vet.registrar_mascota(mascota1)
    vet.registrar_mascota(mascota2)

    # Agregar visitas
    mascota1.agregar_visita("2023-10-01")
    mascota1.agregar_visita("2023-11-15")
    mascota2.agregar_visita("2023-09-20")

    # Mostrar visitas
    vet.mostrar_visitas("Rex")  # Debería mostrar las visitas de Rex
    vet.mostrar_visitas("Miau")  # Debería mostrar las visitas de Miau