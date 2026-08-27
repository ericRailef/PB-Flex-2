from jugador import Jugador
from mago import Mago
from guerrero import Guerrero
from objeto import Objeto
from inventario import Inventario


#MET PRINCIPAL

def main():
    pass

# ============ CREAR JUGADOR =========

new_player = Jugador("Enrique")
new_player2 = Jugador("Jaime")


# ============ CREAR PERSONAJE =========

magician = Mago("Gandal", 12, 50, 150)
warrior = Guerrero("Perseo", 20, 75, 210)


# ============ ASOCIAR JUGADOR CON PERSONAJE =========
# ============ PLAYER 1
new_player.seleccionar_personaje(magician)

new_player.mostrar_personaje()

# ============ PLAYER 2
new_player2.seleccionar_personaje(warrior)

new_player2.mostrar_personaje()


# ============ ATAQUE =========
# ============MAGO
magician.atacar()

# ============GUERRERO
warrior.atacar()


# ============ HABILIDAD =========
# ============MAGO
magician.usar_habilidad()

# ============GUERRERO
warrior.usar_habilidad()


# ============ CREAR OBJETO =========
# ============MAGO
pocion = Objeto("Pocion de vida", "Consumible")
staff = Objeto("Staff del Arcangel", "Arma")

# ============GUERRERO
lanza = Objeto("Lanza de Artemisa", "Arma")
espada = Objeto("Espada de Zeus", "Arma")


# ============ AGREGAR OBJETO AL INVENARIO=========
# ============MAGO
magician.inventario.agregar_objetos(pocion)
magician.inventario.agregar_objetos(staff)

# ============GUERRERO
warrior.inventario.agregar_objetos(lanza)
warrior.inventario.agregar_objetos(espada)


# ============ MOSTRAR INVENARIO=========
# ============MAGO
magician.inventario.mostrar_inventario()  

# ============GUERRERO
warrior.inventario.mostrar_inventario()

# ============ RECIBIR DAÑO=========
# ============MAGO
magician.recibir_danio(20)

# ============GUERRERO
warrior.recibir_danio(35)


if __name__ == "__main__":
    main()


