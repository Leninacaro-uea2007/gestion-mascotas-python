def registrar_mascota():
    """Solicita los datos básicos de una mascota mediante el teclado."""
    print("=== Registro de Mascota ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    edad = int(input("Ingrese la edad de la mascota (en años): "))

    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota

def mostrar_mascota(mascota):
    """Muestra en pantalla la información registrada de forma organizada."""
    print("\n=== Información de la Mascota Registrada ===")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} año(s)")

def main():
    datos_mascota = registrar_mascota()
    mostrar_mascota(datos_mascota)

if _name_ == "_main_":
    main()