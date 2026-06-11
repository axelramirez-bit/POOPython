# Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")


# Fundamentos de la programacion
# Métodos
# Se crea una clase llamada Perro
class Perro:
    #Se crea un metodo llamado ladrar
    # Un metodo s una funcion que eesta adentr de una clase
    #Self representa al objeto que ejecutara el metodo
    def ladrea (self):
        # Esta instruccion muestra el mensaje
        #En este caso representa el sonido qe hace el perro
        print("Guau")
#se crea un objeto llamado mi perro
# apartir de la clase perro
mi_ladrea = Perro()
# Al ejecutarse se mostrra mensaje
mi_ladrea.ladrea()