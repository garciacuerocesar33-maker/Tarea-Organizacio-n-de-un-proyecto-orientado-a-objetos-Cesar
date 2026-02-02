# ejemplo_polimorfismo.py
# polimorfismo, daño() cambia segun si es Guerrero o Mago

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

    def daño(self, enemigo):
        return self.fuerza - enemigo.defensa

    def atacar(self, enemigo):
        daño = self.daño(enemigo)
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

    def daño(self, enemigo):
        return self.fuerza * self.espada - enemigo.defensa

class Mago(Personaje):
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, libro):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.libro = libro

    def daño(self, enemigo):
        return self.inteligencia * self.libro - enemigo.defensa

def combate(jugador_1, jugador_2):
    turno = 1
    while jugador_1.esta_vivo() and jugador_2.esta_vivo():
        print("\nTurno", turno)
        jugador_1.atacar(jugador_2)
        if jugador_2.esta_vivo():
            jugador_2.atacar(jugador_1)
        turno = turno + 1
    print("\nFin")

guerrero = Guerrero("Guts", 18, 12, 5, 90, 5)  # cambie los numeros
mago = Mago("Vanessa", 7, 17, 3, 110, 4)  # cambie los numeros

print("daño guerrero:", guerrero.daño(mago))
print("daño mago:", mago.daño(guerrero))

combate(guerrero, mago)