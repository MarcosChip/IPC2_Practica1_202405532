import libroFisico as lf
import libroDigital as ld
from datetime import datetime

libros = []
codigo = 0

def mostrarMenu():
    print("1. Registrar Libro Fisico")
    print("2. Registrar Libro Digital")
    print("3. Prestar Libro")
    print("4. Devolver Libro")
    print("5. Mostrar Informacion del Libro")
    print("6. Salir")

def registrarLibroFisico():
    global codigo
    print("-----Registro de Libro Fisico-----")
    titulo = input("Ingrese el titulo del Libro: ")
    autor = input("Ingrese el autor del Libro: ")
    no_ejemplar = input("Ingrese el numero de ejemplar del Libro: ")
    libros.append(lf.libroFisico(titulo, autor, codigo, no_ejemplar))
    print("Libro Fisico registrado con exito")
    print(f"El codigo del libro es: {codigo}")
    print("----------------------------------")
    codigo += 1

def registrarLibroDigital():
    global codigo
    print("-----Registro de Libro Digital-----")
    titulo = input("Ingrese el titulo del Libro: ")
    autor = input("Ingrese el autor del Libro: ")
    peso = input("Ingrese el peso del Libro (MB): ")
    libros.append(ld.libroDigital(titulo, autor, codigo, peso))
    print("Libro Digital registrado con exito")
    print(f"El codigo del libro es: {codigo}")
    print("----------------------------------")
    codigo += 1

def prestarLibro():
    print("-----Préstamo de Libro-----")
    try:
        codigo_libro = int(input("Ingrese el codigo del libro a prestar: "))
        encontrado = False
        for libro in libros:
            if libro.codigo == codigo_libro:
                encontrado = True
                if libro.disponible:
                    fecha = datetime.now()
                    libro.fecha = fecha
                    libro.prestamo()
                    print(f"Fecha: {fecha}.")
                    print("Recuerde devolverlo en un lapso de 7 dias.")
                    print("¡Gracias por su preferencia, que lo disfrute!")
                else:
                    print("El libro no esta disponible.")
                break
        if not encontrado:
            print("El codigo ingresado no corresponde a ningun libro registrado.")
    except ValueError:
        print("Entrada inválida. Por favor, ingrese un número.")
    print("----------------------------------")

def devolverLibro():
    print("-----Devolución de Libro-----")
    try:
        codigo_libro = int(input("Ingrese el codigo del libro a devolver: "))
        encontrado = False
        for libro in libros:
            if libro.codigo == codigo_libro:
                encontrado = True
                if not libro.disponible:
                    libro.devolver()
                    fecha_devolucion = datetime.now()
                    diferencia_dias = (fecha_devolucion - libro.fecha).days
                    if diferencia_dias > 7:
                        print(f"El libro fue devuelto con {diferencia_dias - 7} dias de retraso.")
                        print("Por favor, tenga en cuenta que se aplicará una multa por el retraso.")
                    print("Devolución exitosa. Gracias por su preferencia.")
                else:
                    print("Error, ese libro no fue prestado.")
                break
        if not encontrado:
            print("El codigo ingresado no corresponde a ningun libro registrado.")
    except ValueError:
        print("Entrada inválida. Por favor, ingrese un número.")
    print("----------------------------------")

def librosInformacion():
    print("-----Información de Libros-----")
    if not libros:
        print("No hay libros registrados.")
    else:
        for libro in libros:
            print(libro.informacion())
    print("----------------------------------")

def main():
    while True:
        mostrarMenu()
        try:
            opcion = int(input("Seleccione una opción: "))
            if opcion == 1:
                registrarLibroFisico()
            elif opcion == 2:
                registrarLibroDigital()
            elif opcion == 3:
                prestarLibro()
            elif opcion == 4:
                devolverLibro()
            elif opcion == 5:
                librosInformacion()
            elif opcion == 6:
                print("Saliendo del programa...")
                break
            else:
                print("Opción no válida, por favor intente de nuevo.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número.")
            
if __name__ == "__main__":
    main()