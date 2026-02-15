if __name__ == "__main__":
    # Probando la clase Coche
    print("=== PROBANDO CLASE COCHE ===")
    mi_coche = Coche("Toyota", "Corolla", "Rojo")
    mi_coche.mostrar_info()
    mi_coche.acelerar(50)
    mi_coche.acelerar(30)
    mi_coche.frenar(20)
    mi_coche.mostrar_info()
