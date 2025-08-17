import MaterialBiblioteca

class Fisico(MaterialBiblioteca):
    
    def __init__(self, titulo, autor, codigo, no_titular):
        super().__init__(titulo, autor, codigo)
        self.__no_titular = no_titular

    # Getter y Setter  
    def get_no_titular(self):
        return self.__no_titular

    def set_no_titular(self, titular):
        self.__no_titular = titular

    # Metodos
    def informacion(self):
        super().informacion()
        print("Numero de ejemplar: ", self.get_no_titular())
        print("Disponible: ", "Si" if self.get_disponible() else "No")