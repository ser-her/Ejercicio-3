print("\n\n=== PROBANDO CLASE CUENTA BANCARIA ===")
    mi_cuenta = CuentaBancaria("Juan Pérez")
    mi_cuenta.mostrar_saldo()
    mi_cuenta.depositar(1000)
    mi_cuenta.depositar(500)
    mi_cuenta.retirar(300)
    mi_cuenta.retirar(2000)  # Intento de retiro con saldo insuficiente
    mi_cuenta.mostrar_saldo()
    
