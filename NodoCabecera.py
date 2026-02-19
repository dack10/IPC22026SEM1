class NodoCabecera: #Nodo para crear los encabezados de la matriz, tanto por fila y columna
    def __init__(self, id):
        self.id = id #IDENTIFICADOR DE LA CABECERA, SE USARAN NUMEROS PARA IDENTIFICAR
        self.siguiente = None #APUNTADOR A LA SIGUIENTE FILA O COLUMNA
        self.anterior = None #APUNTADOR A LA ANATERIOR FILA O COLUMNA
        self.accesoNodo = None #APUNTADOR A LA CELDA