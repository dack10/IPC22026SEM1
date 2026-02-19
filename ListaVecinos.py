from  NodoVecino import NodoVecino
class ListaVecinos():
    def __init__(self):
        self.frente=NodoVecino()
        self.ultimo=self.frente

    def insertar(self,paso):
        if self.frente.estadoSalud is None:
            self.frente = paso
        elif self.frente.siguiente is None:
            self.frente.siguiente=paso
            self.ultimo=paso
        else:
            self.ultimo.siguiente=paso
            self.ultimo=paso

    def recorrer(self):
        print("LISTA CAMINO")
        aux = self.frente
        contador=0
        while aux!= None:
            if aux.estadoSalud=="enferma":
                contador=contador+1
            aux = aux.siguiente
        
        return contador


    def extraer(self):
        if self.frente!=None:
            aux=self.frente
            print("--------------------------------------")
            print("Entrega de INGREDIENTE "+ str(aux.nombre).upper())
            print("--------------------------------------")
            self.frente=self.frente.siguiente
            aux=None