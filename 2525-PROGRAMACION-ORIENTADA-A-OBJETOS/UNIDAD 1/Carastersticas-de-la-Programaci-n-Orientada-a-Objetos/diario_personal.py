# diario_personal.py
# Este archivo modela un diario personal simple usando POO.
# Incluye clases para Entrada y Diario, con atributos y métodos para interactuar.

class Entrada:
    """
    Clase que representa una entrada en el diario.
    Atributos: fecha, contenido.
    """
    def __init__(self, fecha, contenido):
        self.fecha = fecha  # Atributo público: fecha de la entrada
        self.contenido = contenido  # Atributo público: texto de la entrada

class Diario:
    """
    Clase que representa el diario.
    Atributos: propietario, entradas (lista de objetos Entrada).
    Métodos: agregar_entrada(), mostrar_entradas().
    """
    def __init__(self, propietario):
        self.propietario = propietario  # Atributo público: nombre del propietario
        self.entradas = []  # Lista de entradas

    def agregar_entrada(self, entrada):
        """Método para agregar una entrada al diario."""
        self.entradas.append(entrada)
        print(f"Entrada agregada al diario de {self.propietario} para {entrada.fecha}.")

    def mostrar_entradas(self):
        """Método para mostrar todas las entradas del diario."""
        print(f"Entradas del diario de {self.propietario}:")
        for entrada in self.entradas:
            print(f"- {entrada.fecha}: {entrada.contenido}")

# Ejemplo de uso (demostración de interacción entre objetos)
if __name__ == "__main__":
    # Crear diario
    diario = Diario("Ana")

    # Crear entradas
    entrada1 = Entrada("2023-10-01", "Hoy fui al parque.")
    entrada2 = Entrada("2023-10-02", "Estudié para el examen.")

    # Agregar entradas
    diario.agregar_entrada(entrada1)
    diario.agregar_entrada(entrada2)

    # Mostrar entradas
    diario.mostrar_entradas()  # Debería mostrar ambas entradas