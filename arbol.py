# ESTUDIANTE:
# Yarilis Mileth Garcia Gomez - 2252121

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.hijos = []
        
class arbol: 
    def __init__(self, raiz):
        self.raiz = Nodo(raiz)
    
    # PESO DEL ARBOL   
    def peso(self, nodo):
        if nodo is None:
            return 0
        total = 1
        for hijo in nodo.hijo: 
            total += self.peso(hijo)
        return total
    
    # ORDEN DEL ARBOL
    def orden(self, nodo):
        if nodo is None: 
            return 0
        maxHijos = len(nodo.hijos)
        for hijo in nodo.hijos:
            maxHijos = max(maxHijos, self.orden(hijo))
            
    # ALTURA DEL ARBOL
    def altura(self, nodo):
        if nodo is None:
            return 0
        if not nodo.hijjos:
            return 1
        alturas = []
        for hijo in nodo.hijos:
            alturas.append(self.altura(hijo))
        return 1 + max(alturas)
    
# ENTRADA MANUAL
raiz = input("Ingrese el valor de l raiz: ")
arbol = arbol(raiz)

h1 = Nodo("a")
h2 = Nodo("b")
arbol.raiz.hijos.append(h1)
arbol.raiz.hijos.append(h2)

h1.hijos.append(Nodo("c"))