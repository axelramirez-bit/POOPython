#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")
 # Fundamentos de POO en Python

# Se crea una clase.
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase.
class NombreClase:
# Se define el método constructor.
# __init__ se ejecuta automáticamente al crear un objeto.
# self representa al objeto actual.
# atributol y atributo2 son parámetros que recibirá el constructor.
    def __init__(self, atributol, atributo2):
# Se crea el atributo atributol dentro del objeto.
# Se almacena el valor recibido en el parámetro atributo1.
        self.atributo = atributol
# Se crea el atributo atributo2 dentro del objeto.
# Se almacena el valor recibido en el parámetro atributo2.
        self.atributo2 = atributo2