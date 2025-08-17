import datetime
from datetime import datetime

class materialBiblioteca:

    estado = "disponible"
    fecha = ""

    def __init__(self, titulo, autor, codigo):
        self.titulo = titulo
        self.autor = autor
        self.codigo = codigo

    def __prestamo__(self):
        if self.estado == "disponible":
            self.estado = "prestado"
            print (f"El material '{self.titulo}' ha sido prestado.")
            return True
        else:
            print (f"El material '{self.titulo}' no está disponible para préstamo.")
            return False

    def __devolver__(self):
        self.estado = "disponible"
        return f"El material '{self.titulo}' ha sido devuelto y está ahora disponible."

    def __informacion__(self):
        return f"Titulo: {self.titulo}, Autor: {self.autor}, Codigo: {self.codigo}, Estado: {self.estado}"
    