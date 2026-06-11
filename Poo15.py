#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")
#Fundamentos de Poo en python
# clase Alumno
class Almno:
    def __init__(self, Nombre, Nota1 = 0, Nota2 = 0):
        self.Nombre = Nombre
        self.Nota1 = Nota1
        self.Nota2 = Nota2
    def MostrarPromedio(self):
        Promedio = (self.Nota1 + self.Nota2)/2
        return Promedio
#Crear objeto
Almno = Almno("Axel",67,90)
print("Peomedio:",Almno.MostrarPromedio())