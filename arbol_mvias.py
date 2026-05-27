from nodo_mvias import NodoMVias

class ArbolMVias:
    def __init__(self, orden: int = 3):
        if orden < 3:
            raise ValueError("El orden mínimo debe ser 3")
        self.orden = orden
        self.raiz = None

    # ==========================================
    #       MÉTODOS PRIVADOS AUXILIARES
    # ==========================================
    def _cantidad_claves(self, nodo: NodoMVias) -> int:
        if nodo is None: return 0
        c = 0
        for i in range(self.orden - 1):
            if nodo.get_clave(i) is not None:
                c += 1
        return c

    def _es_hoja(self, nodo: NodoMVias) -> bool:
        if nodo is None: return True
        for i in range(self.orden):
            if nodo.get_hijo(i) is not None:
                return False
        return True

    # ==========================================
    #      MÉTODOS PREVIOS (BUSCAR/INSERTAR)
    # ==========================================
    def buscar(self, clave_a_buscar):
        return self._buscar(self.raiz, clave_a_buscar)

    def _buscar(self, nodo_actual, clave):
        if nodo_actual is None: return None
        cant = self._cantidad_claves(nodo_actual)
        for i in range(cant):
            if clave == nodo_actual.get_clave(i): return nodo_actual.get_valor(i)
            if clave < nodo_actual.get_clave(i): return self._buscar(nodo_actual.get_hijo(i), clave)
        return self._buscar(nodo_actual.get_hijo(cant), clave)

    def insertar(self, clave, valor):
        if self.raiz is None:
            self.raiz = NodoMVias(self.orden)
            self.raiz.set_clave(0, clave)
            self.raiz.set_valor(0, valor)
            return

        nodo_actual = self.raiz
        while nodo_actual is not None:
            pos_existente = -1
            cant_claves = self._cantidad_claves(nodo_actual)
            for i in range(cant_claves):
                if nodo_actual.get_clave(i) == clave: pos_existente = i

            if pos_existente != -1:
                nodo_actual.set_valor(pos_existente, valor)
                break

            if self._es_hoja(nodo_actual):
                if cant_claves < (self.orden - 1):
                    i = cant_claves - 1
                    while i >= 0 and clave < nodo_actual.get_clave(i):
                        nodo_actual.set_clave(i + 1, nodo_actual.get_clave(i))
                        nodo_actual.set_valor(i + 1, nodo_actual.get_valor(i))
                        i -= 1
                    nodo_actual.set_clave(i + 1, clave)
                    nodo_actual.set_valor(i + 1, valor)
                else:
                    pos_bajar = cant_claves
                    for i in range(cant_claves):
                        if clave < nodo_actual.get_clave(i):
                            pos_bajar = i
                            break
                    nuevo = NodoMVias(self.orden)
                    nuevo.set_clave(0, clave)
                    nuevo.set_valor(0, valor)
                    nodo_actual.set_hijo(pos_bajar, nuevo)
                break
            else:
                pos_bajar = cant_claves
                for i in range(cant_claves):
                    if clave < nodo_actual.get_clave(i):
                        pos_bajar = i
                        break
                if nodo_actual.get_hijo(pos_bajar) is None:
                    nuevo = NodoMVias(self.orden)
                    nuevo.set_clave(0, clave)
                    nuevo.set_valor(0, valor)
                    nodo_actual.set_hijo(pos_bajar, nuevo)
                    break
                nodo_actual = nodo_actual.get_hijo(pos_bajar)

    def recorrido_in_orden(self):
        def _in_orden(nodo, lista):
            if nodo is None: return
            cant = self._cantidad_claves(nodo)
            i = 0
            for i in range(cant):
                _in_orden(nodo.get_hijo(i), lista)
                lista.append(nodo.get_clave(i))
            _in_orden(nodo.get_hijo(i + 1), lista)
        
        resultado = []
        _in_orden(self.raiz, resultado)
        return resultado

    # ==========================================
    #     NUEVO: 1. MÉTODO ORDENAR
    # ==========================================
    def ordenar(self):
        """Retorna las claves del árbol ordenadas usando In-Orden"""
        return self.recorrido_in_orden()

    # ==========================================
    #     NUEVO: 2. MÉTODO AVL (Balanceo)
    # ==========================================
    def altura(self, nodo: NodoMVias) -> int:
        if nodo is None: return 0
        altura_max = 0
        for i in range(self.orden):
            h = self.altura(nodo.get_hijo(i))
            if h > altura_max:
                altura_max = h
        return altura_max + 1

    def es_avl(self) -> bool:
        """Verifica si el árbol cumple con las propiedades de balanceo AVL"""
        return self._es_avl(self.raiz)

    def _es_avl(self, nodo: NodoMVias) -> bool:
        if nodo is None: return True
        
        alturas_hijos = []
        for i in range(self.orden):
            alturas_hijos.append(self.altura(nodo.get_hijo(i)))
            
        # En un AVL la diferencia entre el hijo más alto y el más bajo es max 1
        if max(alturas_hijos) - min(alturas_hijos) > 1:
            return False
            
        for i in range(self.orden):
            if not self._es_avl(nodo.get_hijo(i)):
                return False
        return True

    # ==========================================
    #     NUEVO: 3. MÉTODO ELIMINAR
    # ==========================================
    def eliminar(self, clave):
        self.raiz = self._eliminar(self.raiz, clave)

    def _eliminar(self, nodo: NodoMVias, clave):
        if nodo is None: return None

        cant_claves = self._cantidad_claves(nodo)
        pos_clave = -1
        for i in range(cant_claves):
            if nodo.get_clave(i) == clave:
                pos_clave = i
                break

        if pos_clave != -1:
            # CASO 1: Es una hoja (eliminamos y recorremos los demás a la izquierda)
            if self._es_hoja(nodo):
                for i in range(pos_clave, cant_claves - 1):
                    nodo.set_clave(i, nodo.get_clave(i + 1))
                    nodo.set_valor(i, nodo.get_valor(i + 1))
                nodo.set_clave(cant_claves - 1, None)
                nodo.set_valor(cant_claves - 1, None)
                
                if self._cantidad_claves(nodo) == 0:
                    return None
                return nodo
            # CASO 2: Nodo interno (buscamos predecesor o sucesor)
            else:
                hijo_izq = nodo.get_hijo(pos_clave)
                if hijo_izq is not None:
                    predecesor = self._obtener_maximo(hijo_izq)
                    nodo.set_clave(pos_clave, predecesor[0])
                    nodo.set_valor(pos_clave, predecesor[1])
                    nodo.set_hijo(pos_clave, self._eliminar(hijo_izq, predecesor[0]))
                else:
                    hijo_der = nodo.get_hijo(pos_clave + 1)
                    if hijo_der is not None:
                        sucesor = self._obtener_minimo(hijo_der)
                        nodo.set_clave(pos_clave, sucesor[0])
                        nodo.set_valor(pos_clave, sucesor[1])
                        nodo.set_hijo(pos_clave + 1, self._eliminar(hijo_der, sucesor[0]))
                return nodo
        else:
            # Si no está en este nodo, buscamos en los hijos correspondientes
            pos_bajar = cant_claves
            for i in range(cant_claves):
                if clave < nodo.get_clave(i):
                    pos_bajar = i
                    break
            nodo.set_hijo(pos_bajar, self._eliminar(nodo.get_hijo(pos_bajar), clave))
            return nodo

    def _obtener_maximo(self, nodo: NodoMVias):
        if nodo is None: return None
        cant = self._cantidad_claves(nodo)
        if nodo.get_hijo(cant) is None:
            return (nodo.get_clave(cant - 1), nodo.get_valor(cant - 1))
        return self._obtener_maximo(nodo.get_hijo(cant))

    def _obtener_minimo(self, nodo: NodoMVias):
        if nodo is None: return None
        if nodo.get_hijo(0) is None:
            return (nodo.get_clave(0), nodo.get_valor(0))
        return self._obtener_minimo(nodo.get_hijo(0))