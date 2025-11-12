class Empleado:
    def __init__(self, nombre, cargo, sueldo):
        self.__nombre = nombre
        self.__cargo = cargo
        self.__sueldo = sueldo

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_cargo(self, cargo):
        self.__cargo = cargo

    def set_sueldo(self, sueldo):
        self.__sueldo = sueldo

    def get_nombre(self):
        return self.__nombre

    def get_cargo(self):
        return self.__cargo

    def get_sueldo(self):
        return self.__sueldo

    def aumentar_sueldo(self, porcentaje):
        aumento = self.__sueldo * (porcentaje / 100)
        self.__sueldo += aumento
        print(f"Sueldo aumentado en {porcentaje}%.")

    def mostrar_datos(self):
        print("\n--- Datos del Empleado ---")
        print(f"Nombre: {self.__nombre}")
        print(f"Cargo: {self.__cargo}")
        print(f"Sueldo actual: S/. {self.__sueldo:.2f}")

nombre = input("Ingrese el nombre del empleado: ")
cargo = input("Ingrese el cargo del empleado: ")
sueldo = float(input("Ingrese el sueldo del empleado: "))

empleado1 = Empleado(nombre, cargo, sueldo)
empleado1.mostrar_datos()

porcentaje = float(input("\nIngrese el porcentaje de aumento de sueldo: "))
empleado1.aumentar_sueldo(porcentaje)
empleado1.mostrar_datos()
