class Rectangulo:
    def __init__(rectangulo, ancho, alto):
        rectangulo.ancho = ancho
        rectangulo.alto = alto

    def calcular_area(rectangulo):
        return rectangulo.ancho * rectangulo.alto

    def calcular_perimetro(rectangulo):

        return 2 * (rectangulo.ancho + rectangulo.alto)

    def mostrar_info(rectangulo):
        # Corregimos las llaves y llamamos a los métodos con ()
        area = rectangulo.calcular_area()
        perimetro = rectangulo.calcular_perimetro()
        
        print(f"Ancho: {rectangulo.ancho}, Alto: {rectangulo.alto}, Area: {area}, Perímetro: {perimetro}")
