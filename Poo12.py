#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")

# Fundamentos de POO en Python
# Se crea una clase llamada Animal.
# Esta será la clase padre o superclase.
class Animal:
    # Se define un método llamado sonido.
    # Este método devuelve un sonido genérico.
    def sonido(self):
        # Retorna el texto "Sonido genérico".
        return "Sonido genérico"
# Se crea una clase llamada Perro.
# Entre paréntesis se indica que Perro hereda de Animal.
# Perro se convierte en la clase hija o subclase.
class Perro(Animal):
    # Se crea nuevamente el método sonido.
    # Este método reemplaza al método sonido heredado de Animal.
    def sonido (self):
        #Retorna el sonido específico del perro.
            return "Guau"
# Se crea un objeto llamado mi_perro
# utilizando la clase Perro.
mi_perro = Perro()
# Se ejecuta el método sonido() del objeto.
# Como Perro tiene su propio método sonido(),
# se ejecuta el de la clase Perro y no el de Animal.
print(mi_perro.sonido())