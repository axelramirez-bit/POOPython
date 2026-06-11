#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")
# Fundamentos de la programacion
# Atributos

#Se crea una clase llamada Perro
# La clase es una plantilla para creara objetos de tipo perro
class Perro:
    #Sedefine el constructor de la clase
    # Este metodo se ejecuta auatomaticamente cuando se crea un objeto
    # Self representa el objeto de actual
    # Nombre recibe el nombr de perro
    #Raza recibe la la Raaza del perro
    def __init__(self, Nombre,Raza):
        # Se crea el atributo marca y se guarda
        # El valor recibidp en el parametro
        self.Nombre = Nombre
        # Se crea el atributo marca y se guarda
        # El valor recibidp en el parametro
        self.Raza = Raza
        