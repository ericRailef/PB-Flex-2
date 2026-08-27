
from inventario import Inventario
# clase Personaje

class Personaje:
    
    def __init__(self, nombre, nivel, vida):
        self.nombre = nombre
        self.edad = nivel
        self.vida = vida
        self.inventario = Inventario()

    def atacar(self):
        return f"{self.nombre} realiza un ataque."

    def recibir_danio(self, danio):

        self.vida -+ danio
        #self.vida = self.vida - danio

        if self.vida < 0:
            self.vida = 0

        print(f"{self.nombre} recibio {danio} puntos de daño")
        print(f"la vida actual es: {self.vida}")

    def usar_habilidad(self):
        print(f"La vida actual es: {self.vida}")

    

