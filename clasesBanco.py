class CuentaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0.0
    
    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito exitoso. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("La cantidad a depositar debe ser positiva")
    
    def retirar(self, cantidad):
        if cantidad > 0:
            if cantidad <= self.saldo:
                self.saldo -= cantidad
                print(f"Retiro exitoso. Nuevo saldo: ${self.saldo:.2f}")
            else:
                print("Saldo insuficiente")
        else:
            print("La cantidad a retirar debe ser positiva")
    
    def mostrar_saldo(self):
        print(f"\n--- Cuenta de {self.titular} ---")
        print(f"Saldo actual: ${self.saldo:.2f}")


