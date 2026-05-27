from nodo_mvias import NodoMVias

class ArbolMVias:
    def __init__(self, orden: int = 3):
        self.orden = orden
        self.raiz = None

    def get_raiz(self):
        return self.raiz

    def set_raiz(self, nodo: NodoMVias):
        self.raiz = nodo