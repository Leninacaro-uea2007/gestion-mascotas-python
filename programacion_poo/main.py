from mascota import Mascota

def main():
    # Creación de dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Ejecución de los métodos para el primer objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Ejecución de los métodos para el segundo objeto
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

if _name_ == "_main_":
    main()