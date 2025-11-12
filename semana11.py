class Libro:
    def __init__(self, titulo, autor, anio_publicacion, estado):
        self.__titulo = titulo
        self.__autor = autor
        self.__anio_publicacion = anio_publicacion
        self.__estado = estado

    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_autor(self, autor):
        self.__autor = autor

    def set_anio(self, anio):
        self.__anio_publicacion = anio

    def set_estado(self, estado):
        self.__estado = estado

    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor

    def get_anio(self):
        return self.__anio_publicacion

    def get_estado(self):
        return self.__estado

    def mostrar_datos(self):
        print("\n--- Información del Libro ---")
        print(f"Título: {self.__titulo}")
        print(f"Autor: {self.__autor}")
        print(f"Año de publicación: {self.__anio_publicacion}")
        print(f"Estado: {self.__estado}")

titulo = input("Ingrese el título del libro: ")
autor = input("Ingrese el autor del libro: ")
anio = input("Ingrese el año de publicación: ")
estado = input("Ingrese el estado del libro (Disponible / Prestado): ")

libro1 = Libro(titulo, autor, anio, estado)
libro1.mostrar_datos()
