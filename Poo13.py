#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")
# Fundamentos de Poo en python
# Se crea una clase llamada peo.
class Perro:
    # metodo sonido
    # Devuelve un sonido del perro
    def sonido(self):
        # Reorna la palabra Guau
        return "Guau"
# Se crea una clasellamada gato
class Gato:
    #Metodo sonido
    #Tiwnw wl mismo nombre que el metodo de la clase Perro.
    def sonido(self):
        return "Miu"
# Se crea una lista llamada animales
# Dentrp de la lsita se almacenan objetos de diferentes clases
Animales = [Perro(), Gato()]
for animal in Animales:
    print(animal.sonido())