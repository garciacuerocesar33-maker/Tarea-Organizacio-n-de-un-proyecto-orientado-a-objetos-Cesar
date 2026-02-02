# ejemplo_abstraccion.py
# esto es abstraccion, la clase esconde cosas complicadas y solo muestra lo basico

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
        if enemigo.esta_vivo():
            print("Vida de", enemigo.nombre, "es", enemigo.vida)
        else:
            enemigo.morir()

    def morir(self):
        self.vida = 0
        print(self.nombre, "ha muerto")

# ejemplo de uso, creo dos personajes y los hago pelear
personaje_1 = Personaje("Guts", 20, 10, 4, 100)
personaje_2 = Personaje("Vanessa", 5, 15, 4, 100)

personaje_1.atributos()
personaje_2.atributos()

# combate simple, como en el ejemplo del maestro
turno = 1
while personaje_1.esta_vivo() and personaje_2.esta_vivo():
    print("\nTurno", turno)
    personaje_1.atacar(personaje_2)
    if personaje_2.esta_vivo():
        personaje_2.atacar(personaje_1)
    turno = turno + 1

print("\nFin del combate")
