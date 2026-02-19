from os import system
from NodoInterno import NodoInterno
from ListaCabeceras import listaCabeceras
from NodoCabecera import NodoCabecera
from ListaVecinos import ListaVecinos
from NodoVecino import NodoVecino
# clase para el manejo de la matriz, controla tanto la insercion de nodos tipo encabezado 
# como la insercion de nodos internos a la matriz, se maneja ordenamiento ascendente
class matriz:
    
    def __init__(self):
        self.eFilas = listaCabeceras()  # instancia lista encabezados por filas
        self.eColumnas = listaCabeceras()# instancia lista encabezados por columnas
      

    def insertar(self, fila, columna, estadoSalud,orilla,esquina):
        nuevo = NodoInterno(fila, columna,estadoSalud,orilla,esquina)

        # insercion encabezado por filas
        eFila = self.eFilas.getEncabezado(fila)
        if eFila == None:                           # no existe el encabezado solicitado
            eFila = NodoCabecera(fila)            # se crea el nuevo encabezado
            eFila.accesoNodo = nuevo
            self.eFilas.setEncabezado(eFila)        
        else:                                       # ya existe el encabezado solicitado
            if nuevo.columna < eFila.accesoNodo.columna: 
                nuevo.derecha = eFila.accesoNodo      # se inserta al inicio de esa lista
                eFila.accesoNodo.izquierda = nuevo
                eFila.accesoNodo = nuevo
            else:
                actual = eFila.accesoNodo
                while actual.derecha != None:
                    if nuevo.columna < actual.derecha.columna:
                        nuevo.derecha = actual.derecha  # se inserta en medio de la lista
                        actual.derecha.izquierda = nuevo
                        nuevo.izquierda = actual
                        actual.derecha = nuevo
                        break
                    actual = actual.derecha
                
                if actual.derecha == None:
                    actual.derecha = nuevo            # se inserta al final de la lista
                    nuevo.izquierda = actual
        

        # insercion encabezado por columnas
        eColumna = self.eColumnas.getEncabezado(columna)
        if eColumna == None:                           # no existe el encabezado solicitado
            eColumna = NodoCabecera(columna)            # se crea el nuevo encabezado
            eColumna.accesoNodo = nuevo
            self.eColumnas.setEncabezado(eColumna)        
        else:                                       # ya existe el encabezado solicitado
            if nuevo.fila < eColumna.accesoNodo.fila: 
                nuevo.abajo = eColumna.accesoNodo      # se inserta al inicio de esa lista
                eColumna.accesoNodo.arriba = nuevo
                eColumna.accesoNodo = nuevo
            else:
                actual = eColumna.accesoNodo
                while actual.abajo != None:
                    if nuevo.fila < actual.abajo.fila:
                        nuevo.abajo = actual.abajo  # se inserta en medio de la lista
                        actual.abajo.arriba = nuevo
                        nuevo.arriba = actual
                        actual.abajo = nuevo
                        break
                    actual = actual.abajo
                
                if actual.abajo == None:
                    actual.abajo = nuevo            # se inserta al final de la lista
                    nuevo.arriba = actual


    def numeroFilas(self):
        contador=0
        eFila = self.eFilas.primero
        while  eFila!=None:
            actual=eFila.accesoNodo
            contador+=1
            eFila=eFila.siguiente 
        return contador

    def recorrerFilas(self):
        eFila = self.eFilas.primero
        print("\n****************** Recorrido por filas ******************")
        while  eFila!=None:
            actual=eFila.accesoNodo
            print("\nFila "+ str(actual.fila))
            print("Columna   valor")
            while actual!=None:
                print(str(actual.columna)+"        "+str(actual.estadoSalud))
                actual=actual.derecha   
            eFila=eFila.siguiente 
        print("****************** Fin recorrido por filas ******************\n")
    

    def numeroColumnas(self):
        contador=0
        eColumna = self.eColumnas.primero
        while eColumna != None:
            actual = eColumna.accesoNodo
            contador+=1
            eColumna = eColumna.siguiente       
        return contador     


    def recorrerColumnas(self):
        eColumna = self.eColumnas.primero
        print("\n****************** Recorrido por columnas ******************")

        while eColumna != None:

            actual = eColumna.accesoNodo
            print("\nColumna "+str(actual.columna))
            print("Fila   Valor")
            while actual != None:
                print(str(actual.fila)+"      "+actual.estadoSalud)
                actual = actual.abajo
            
            eColumna = eColumna.siguiente            
        print("****************** Fin recorrido por columnas ******************\n")
    
    def ingresarUnidadMilitar(self,fila,columna,capacidad):
        eFila = self.eFilas.primero
        while eFila!=None:
            actual=eFila.accesoNodo
            while actual!=None:
                columnaActual=actual.columna
                filaActual=actual.fila
                if columnaActual==columna and filaActual==fila:
                    actual.unidadMilitar=True
                    actual.tipo="M"
                    actual.transitable=True
                    actual.capacidadMilitar=int(capacidad)
                actual=actual.derecha
            eFila=eFila.siguiente

    def getEstadoSaludCelda(self,fila,columna):
        efila = self.eFilas.primero
        while efila!=None:
            actual=efila.accesoNodo
            while actual!=None:
                filaActual=actual.fila
                columnaActual=actual.columna
                if columnaActual==columna and filaActual==fila:
                    return actual.estadoSalud
                actual=actual.derecha
            efila=efila.siguiente

    def leerCeldasVecinas(self, fila,columna):
        vecinos = ListaVecinos()
        efila = self.eFilas.primero
        while efila!=None:
            actual=efila.accesoNodo
            while actual!=None:
                filaActual=actual.fila
                columnaActual=actual.columna
                if columnaActual==columna and filaActual==fila:
                    if actual.estadoSalud=="sano":
                        esi=NodoVecino(self.getEstadoSaludCelda(fila-1,columna-1))
                        sup=NodoVecino(self.getEstadoSaludCelda(fila-1,columna))
                        esd=NodoVecino(self.getEstadoSaludCelda(fila-1,columna+1))

                        izq=NodoVecino(self.getEstadoSaludCelda(fila,columna-1))
                        der=NodoVecino(self.getEstadoSaludCelda(fila,columna+1))

                        eii=NodoVecino(self.getEstadoSaludCelda(fila+1,columna-1))
                        inf=NodoVecino(self.getEstadoSaludCelda(fila+1,columna))
                        eid=NodoVecino(self.getEstadoSaludCelda(fila+1,columna+1))
                        vecinos.insertar(esi)
                        vecinos.insertar(sup)
                        vecinos.insertar(esd)
                        vecinos.insertar(izq)
                        vecinos.insertar(der)
                        vecinos.insertar(eii)
                        vecinos.insertar(inf)
                        vecinos.insertar(eid)
                        contagiados=vecinos.recorrer()
                        if contagiados==3:
                            actual.estadoSalud="enferma"
                            print("Se cambio el estado de la celda actual a enferma por 3 vecinos contagiados")
                            break
                        

                actual=actual.derecha
                    
            efila=efila.siguiente

   


