
class CuentaBancaria:

    def __init__(self):
        self.titular="Natalia Godinez"
        self.saldo=0

#Metodos
    def depositar(self, cantidad):
        self.saldo+=cantidad
    
    def retirar(self,cantidad):
        if cantidad<= self.saldo:
            self.saldo-=cantidad
        else:
            print("Fondos insuficientes")
    
    def mostrar_saldo(self):
        print("Titular: ",self.titular)
        print("Saldo actual: ", self.saldo)
        
