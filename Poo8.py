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
    #Se crea un atributo de clase llamado ruedas
    #Est3 atributo pertenece a la clase carro.
    #Tdos los objetos creados a partir de esata clase
    #Compartiran este mismo valor
    ruedas = 4
#Se muestra el valor del aributo de clase ruedad
# o es necesario crear un objeto para eccede a el
# Se accede directamente utilizandoel nombre de la clase
print(Carro.ruedas)