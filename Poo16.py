#Axel Ramirez ASRL
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("AXEL")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.LIGHTCYAN_EX + "Texto en color 👌")

#Fundaentos De POO en python
# Se crea una clase llamada CuentaBancaria
#Sirve para crear objetos de Cuenta Bancaria
class CuentaBancaria:
    #Constructior
    # titular recibe el nombre del complementario de la cuentaa
    # Saldo = 0 Indica que si no se envia un saldo
    # Automaticamente Inicaiara con cero.
    def __init__(self, Titular, Saldo):
        #Atributo publico qe almacena el nombre del titular
        self.Titular = Titular
        #Atriburo privado que almacena el saldo
        #Lsos dos guiones abajos indican encapsulamineto
        self.__Saldo = Saldo
    #Metodo para depositar dinero.
    def Depositar(self, Cantidad):
            # Suma la cantidad recibida al saldo actual
            self.__Saldo += Cantidad
            # Muestra un mensajeconfirmando el deposito
            print(f"Deposito de {Cantidad} Realiado 👌")
    #MEtodo para retirar el dinero
    def Retirar(self, Cantidad):
        #Veroficar qsi existe saldo suficiente
        if Cantidad <= self.__Saldo:
            #Resta la cantidad al saldo disponile
            self.__Saldo -= Cantidad
            #Muestra mensaje de retiro exitoso
            print(f"Retiro de {Cantidad} Realizado")
        else:
            #Muestra mensaje si el saldo es insuficiente
            print("Saldoo Insuficiente")
    def Mostre_Saldo (self):
        #uestra el saldo disponible
        print(f"saldo Dsiponible: {self.__Saldo}")
# Se crea un objeto llamado cuenta.
# Titular = Carlos
# Saldo Inicial = 1000
Cuenta = CuentaBancaria("Carlos",1000)
Cuenta.Depositar(67)
Cuenta.Retirar(44)
Cuenta.Mostre_Saldo()
