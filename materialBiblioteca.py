from abc import ABC, abstractmethod

class materialBiblioteca(ABC):

    def __init__(self, titulo, autor, codigo):
        self.__titulo = titulo
        self.__autor = autor
        self.__codigo = codigo
        __disponible = True
        __fecha = None

    # Getters 
    def get_titulo(self):
        return self.__titulo
    
    def get_autor(self):
        return self.__autor
    
    def get_codigo(self):
        return self.__codigo
    
    def get_disponible(self):
        return self.__disponible
    
    def get_fecha(self):
        return self.__fecha
    
    # Setters
    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_autor(self, autor):
        self.__autor = autor

    def set_codigo(self, codigo):
        self.__codigo = codigo

    def set_disponible(self, disponible):
        self.__disponible = disponible

    def set_fecha(self, fecha):
        self.__fecha = fecha

    # Metodos abstractos
    @abstractmethod
    def informacion(self):
        print("Titulo: ", self.get_titulo())
        print("Autor: ", self.get_autor())
        print("Codigo: ", self.get_codigo())
        print("\n")

    def prestar(self):
        self.set_disponible(False)
        print("Libro prestado con exito.\n")

    def devolver(self):
        self.set_disponible(True)
        print("Libro devuelto con exito.\n")