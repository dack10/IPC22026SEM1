#Nodo interno en la matriz
class NodoInterno:
    def __init__(self, fila=None,columna=None,estadoSalud=None,orilla=None,esquina=None):
        self.fila = fila
        self.columna = columna
        self.estadoSalud=estadoSalud
        self.derecha = None
        self.izquierda = None
        self.arriba = None 
        self.abajo = None
        self.orilla=orilla
        self.esquina=esquina
        
