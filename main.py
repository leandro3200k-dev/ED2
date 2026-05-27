from arbol_mvias import ArbolMVias

if __name__ == "__main__":
    arbol = ArbolMVias(orden=3)

    print("=== INSERTANDO DATOS ===")
    arbol.insertar(50, "Cincuenta")
    arbol.insertar(20, "Veinte")
    arbol.insertar(70, "Setenta")
    arbol.insertar(10, "Diez")
    arbol.insertar(30, "Treinta")
    arbol.insertar(60, "Sesenta")
    arbol.insertar(90, "Noventa")

    print("\n1. MÉTODO ORDENAR")
    print(arbol.ordenar())  # Salida esperada: [10, 20, 30, 50, 60, 70, 90]

    print("\n2. MÉTODO AVL (Balanceado)")
    print(f"¿El árbol cumple propiedades AVL? {arbol.es_avl()}") 
    # Saldrá True porque los insertamos de manera balanceada en altura

    print("\n3. MÉTODO ELIMINAR (Eliminamos el 50 - Nodo Interno)")
    arbol.eliminar(50)
    print("Árbol después de eliminar 50:", arbol.ordenar()) 
    # Salida esperada: [10, 20, 30, 60, 70, 90]
    
    print("\nEliminando el 10 - Nodo Hoja")
    arbol.eliminar(10)
    print("Árbol después de eliminar 10:", arbol.ordenar())