class Mascota:
    """Clase que representa a una mascota mediante abstracción de sus datos y comportamientos."""

    def _init_(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra en pantalla los atributos de la mascota de forma organizada."""
        print("=== Información de la Mascota ===")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Simula el sonido característico según la especie de la mascota."""
        especie_min = self.especie.lower()
        if especie_min == "perro":
            sonido = "¡Guau, guau!"
        elif especie_min == "gato":
            sonido = "¡Miau, miau!"
        elif especie_min == "ave":
            sonido = "¡Pío, pío!"
        else:
            sonido = "hace un sonido característico."
        print(f"{self.nombre} dice: {sonido}\n")