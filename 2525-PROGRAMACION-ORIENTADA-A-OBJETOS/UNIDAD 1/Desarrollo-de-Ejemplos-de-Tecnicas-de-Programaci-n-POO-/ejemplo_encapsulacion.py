# ejemplo_encapsulacion.py
# encapsulacion, los atributos con _ son como privados, usas metodos para cambiarlos

class Personaje:
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida):
        self._nombre = nombre
        self._fuerza = fuerza
        self._inteligencia = inteligencia
        self._defensa = defensa
        self._vida = vida

    def get_nombre(self):
        return self._nombre

    def get_vida(self):
        return self._vida

    def set_vida(self, nueva_vida):
        if nueva_vida < 0:
            self._vida = 0  # no dejar vida negativa
        else:
            self._vida = nueva_vida

    def atributos(self):
        print(self._nombre, ":", sep="")
        print("·Fuerza:", self._fuerza)
        print("·Inteligencia:", self._inteligencia)
        print("·Defensa:", self._defensa)
        print("·Vida:", self._vida)

    def esta_vivo(self):
        return self._vida > 0

    def atacar(self, enemigo):
        daño = self._fuerza - enemigo._defensa
        enemigo.set_vida(enemigo.get_vida() - daño)  # uso setter
        print(self._nombre, "ha realizado", daño, "puntos de daño a", enemigo.get_nombre())
        if not enemigo.esta_vivo():
            enemigo.morir()

    def morir(self):
        self.set_vida(0)
        print(self._nombre, "ha muerto")

# ejemplo, creo un personaje y pruebo
personaje = Personaje("Guts", 18, 12, 5, 90)  # cambie los numeros
personaje.atributos()

personaje.set_vida(50)
print("vida ahora:", personaje.get_vida())

# si cambio directo, no es buena idea pero se puede
personaje._vida = -10
print("vida despues de cambiar directo:", personaje.get_vida())