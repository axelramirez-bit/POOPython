#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")
# Se crea una clase
class Carro:
    #contructor de la clase
    #Se ejecuta automaticamente al crear un objeto
    def __init__(self, Marca, Modelo ):
        #Se crea el atributo marca y se guarda
        #El valor recibidp en el parametro
        self.Marca = Marca
        # Se crea el atributo marca y se guarda
        # El valor recibidp en el parametro
        self.Modelo = Modelo
#se crea un objeto llamado micaarro
# La marca sera Toyora y el modelo Corolla
mi_carro = Carro("Toyota", "Corolla")
#Se emprima el
print(mi_carro)
print(mi_carro.Marca)
print(mi_carro.Modelo)