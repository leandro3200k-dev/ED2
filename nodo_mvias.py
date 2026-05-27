class NodoMVias:
    def __init__(self, orden: int):
        self.orden = orden
        # Estructuras de datos internas para simular los enlaces
        self.lista_claves = [None] * (orden - 1)
        self.lista_valores = [None] * (orden - 1)
        self.lista_hijos = [None] * orden

   

    def get_clave(self, posicion: int):
        return self.lista_claves[posicion]

    def set_clave(self, posicion: int, clave):
        self.lista_claves[posicion] = clave

    def get_valor(self, posicion: int):
        return self.lista_valores[posicion]

    def set_valor(self, posicion: int, valor):
        self.lista_valores[posicion] = valor

    def get_hijo(self, posicion: int):
        return self.lista_hijos[posicion]

    def set_hijo(self, posicion: int, nodo_hijo):
        self.lista_hijos[posicion] = nodo_hijo