import random
from LibroFisico import Fisico
from LibroDigital import Digital
from datetime import datetime

def mostrarMenu():
    print("1. Registrar Libro Fisico")
    print("2. Registrar Libro Digital")
    print("3. Prestar Libro")
    print("4. Devolver Libro")
    print("5. Mostrar Informacion del Libro")
    print("6. Mostrar Informacion de Libros")
    print("7. Salir")

def agregar_libro(libro, libros):
        libros.append(libro)
        print("Libro agregado a la biblioteca.\n")

def registrarLibroFisico(libros):
    print("-----Registro de Libro Fisico-----")
    titulo = input("Ingrese el titulo del Libro: ")
    autor = input("Ingrese el autor del Libro: ")
    codigo = random.randint(1000, 9999)
    no_ejemplar = input("Ingrese el numero de ejemplar del Libro: ")
    
    print(f"El codigo del libro es: {codigo}")
    agregar_libro(Fisico(titulo, autor, codigo, no_ejemplar), libros)
    print("----------------------------------")

def registrarLibroDigital(libros):
    print("-----Registro de Libro Digital-----")
    titulo = input("Ingrese el titulo del Libro: ")
    autor = input("Ingrese el autor del Libro: ")
    codigo = random.randint(1000, 9999)
    peso = print("Ingrese el peso del Libro (MB): ")
    
    print(f"El codigo del libro es: {codigo}")
    agregar_libro(Digital(titulo, autor, codigo, peso), libros)
    print("----------------------------------")

def prestarLibro(libros):
    print("-----Préstamo de Libro-----")
    codigo_libro = input("Ingrese el codigo del libro a prestar: ")
    for libro in libros:
        if libro.codigo == codigo_libro:
            if libro.disponible:
                libro.prestar()
                libro.fecha = datetime.now()
            else:
                print("Error, ese libro ya fue prestado.")
            break
    else: print("El codigo ingresado no corresponde a ningun libro registrado.")
    print("----------------------------------")

def devolverLibro(libros):
    print("-----Devolución de Libro-----")
    codigo_libro = input("Ingrese el codigo del libro a devolver: ")
    for libro in libros:
        if libro.codigo == codigo_libro:
            if not libro.disponible:
                libro.devolver()
                fecha_devolucion = datetime.now()
                diferencia_dias = (fecha_devolucion - libro.fecha).days
                
                if isinstance(libro, Fisico):
                    if diferencia_dias > 7:
                        print("El libro fue devuelto con retraso. Ser mas responsable.")
                elif isinstance(libro, Digital):
                    if diferencia_dias > 3:
                        print("El libro fue devuelto con retraso. Ser mas responsable.")
            else:
                print("Error, ese libro no fue prestado.")
    print("----------------------------------")

def librosInformacion(libros):
    print("-----Información de Libros-----")
    for libro in libros:
        print(libro.informacion())
    print("----------------------------------")

def libroInformacion(libros):
    print("-----Informacion libro-----")
    codigo = input("Ingrese el codigo del libro a buscar: ")
    for libro in libros:
        if libro.codigo == codigo:
            libro.informacion()
            break
    else:
        print("El codigo ingresado no corresponde a ningun libro registrado.")

def main():
    libros = []
    while True:
        mostrarMenu()
        opcion = int(input("Seleccione una opción: "))
        if opcion == 1:
            registrarLibroFisico(libros)
        elif opcion == 2:
            registrarLibroDigital(libros)
        elif opcion == 3:
            prestarLibro(libros)
        elif opcion == 4:
            devolverLibro(libros)
        elif opcion == 5:
            librosInformacion(libros)
        elif opcion == 6:
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida, por favor intente de nuevo.")
        mostrarMenu()
    
if __name__ == "__main__":
    main()