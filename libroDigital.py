import MaterialBiblioteca

class Digital(MaterialBiblioteca):

    def __init__(self, titulo, autor, codigo, peso):
        super().__init__(titulo, autor, codigo)
        self.__peso = peso

    # Getter y Setter
    def get_peso(self):
        return self.__peso

    def set_peso(self, peso):
        self.__peso = peso
    
    # Metodos
    def informacion(self):
        super().informacion()
        print("Peso: ", self.get_peso(), "MB")
        print("Disponible: ", "Si" if self.get_disponible() else "No")