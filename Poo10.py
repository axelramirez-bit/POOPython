# Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")


# Fundamentos de la programacion
# Métodos con parametros

# Se crea la clase llamada persona
class Persona:
    #Se Define un metddo llamado saludar
    # Self representa al objeto que ejecuta el metodo
    def saludar (self,Nombre):
        print(f"Hola,{Nombre}")
# Se crea un objeto llamdo p apartir de la persona
p = Persona()
# El objeto p ejecuta el meodo saludar
# Se envia el valor "Valentin" como argumento
# al paramero nomre
p.saludar("Valentino")