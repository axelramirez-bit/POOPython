#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")

# Fundamentos de POO en Python
# Se crea una clase llamada CuentaBancaria
class CuentaBancaria:
# Constructor de la clase
    def __init__(self, saldo):
# Atributo privado
# El usuario no debe modificarlo directamente
        self.___saldo = saldo
# Método público para depositar dinero
    def depositar (self, cantidad):
# Proceso interno oculto al usuario
       self.___saldo += cantidad
    print("Depósito realizado correctamente")
# Método público para consultar saldo
    def consultar_saldo(self):
# Devuelve el saldo actual
        return self.___saldo
# Crear objeto
cuenta = CuentaBancaria(1000)
# Depositar dinero cuenta.depositar (500)
# Consultar saldo
print("Saldo actual:", cuenta.consultar_saldo())