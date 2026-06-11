#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")
# Fundamentos de POO en Python
# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos de tipo Person
class Persona:
# Se define el método constructor.
# Este método se ejecuta automáticamente al crear un objeto. # self representa al objeto actual.
# nombre y edad son datos que recibirá el objeto.
    def __init__(self, nombre, edad):
# Se crea el atributo nombre dentro del objeto.
# Se almacena el valor recibido en el parámetro nombre.
        self.nombre =nombre
# Se crea el atributo edad dentro del objeto.
# Se almacena el valor recibido en el parámetro edad.
        self.edad =edad
# Se crea un objeto llamado personal utilizando la clase Persona. # Se envían dos datos al constructor:
# nombre = "Carlos"
# edad = 30
personal = Persona("Carlos", 30)
# Se imprime el valor almacenado en el atributo nombre # del objeto personal.
# El resultado que aparecerá en pantalla sera: Carlos
print(personal.nombre)
