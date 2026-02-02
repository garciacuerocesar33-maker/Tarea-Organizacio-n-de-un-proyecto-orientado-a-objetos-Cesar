# ejemplo_herencia.py
# herencia, Guerrero y Mago usan lo de Personaje y agregan cosas

class Personaje:
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida):
        self.nombre = nombre
        self.fuerza = fuerza
        self.inteligencia = inteligencia
        self.defensa = defensa
        self.vida = vida

    def atributos(self):
        print(self.nombre, ":", sep="")
        print("·Fuerza:", self.fuerza)
        print("·Inteligencia:", self.inteligencia)
        print("·Defensa:", self.defensa)
        print("·Vida:", self.vida)

    def esta_vivo(self):
        return self.vida > 0

    def atacar(self, enemigo):
        daño = self.fuerza - enemigo.defensa
        enemigo.vida = enemigo.vida - daño
        print(self.nombre, "ha realizado", daño, "puntos de daño a", enemigo.nombre)
        if not enemigo.esta_vivo():
            enemigo.morir()

    def morir(self):
        self.vida = 0
        print(self.nombre, "ha muerto")

class Guerrero(Personaje):
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, espada):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.espada = espada

    def atributos(self):
        super().atributos()
        print("·Espada:", self.espada)

class Mago(Personaje):
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, libro):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.libro = libro

    def atributos(self):
        super().atributos()
        print("·Libro:", self.libro)

# ejemplo, creo uno de cada
guerrero = Guerrero("Guts", 18, 12, 5, 90, 5)  # cambie los numeros
mago = Mago("Vanessa", 7, 17, 3, 110, 4)  # cambie los numeros

print("guerrero:")
guerrero.atributos()

print("\nmago:")
mago.atributos()

guerrero.atacar(mago)  # usan metodo heredado