# Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")


# Fundamentos de POO en python
# Atributos de instancia

#Se crea una clase
class Carro:
    #Se define el construcor
    # Este metodoo se ejecuta  automaticamente
    # Self representa a objeto actual
    #Color es un dato que recibira al objetp
    def __init__(self, Color):
        # Se define el contructoe de la clase 
        self.Color = Color