from Matriz import matriz
from os import system,startfile

def graficarMatriz(fila,columna,Matriz=matriz()):
    graphviz='''
        digraph L{
        node[shape=box fillcolor="white" style=filled]
        subgraph cluster_p{
        label= "REJILLA: '''+"CELULA OBSERVADA"+''' " '''
    graphviz=graphviz+'''
        bgcolor = "white"
        penwidth=5
        raiz[label ='''+str(columna)+''']
        edge[dir ="none" style=invisible]
        /*Aqui creamos las cabeceras
        de las filas*/'''
    cant=int(fila)*int(columna)

    for color in range(1,int(fila)+1):
        graphviz=graphviz+'''
        Fila'''+str(color)+'''[label=" ''' +str(color)+'''",group='''+str(1)+'''];'''
    for filaaa in range(1,int(fila)):
        graphviz=graphviz+'''
        Fila'''+str(filaaa)+'''->Fila'''+str(filaaa+1)+'''
            '''
    for col in range(1,int(columna)+1):
        graphviz=graphviz+'''
        Columna'''+str(col)+'''[label=" ''' +str(col)+'''",group='''+str(col+1)+'''];'''
    for colum in range(1,int(columna)):
        graphviz=graphviz+'''
        Columna'''+str(colum)+'''->Columna'''+str(colum+1)+'''
            '''
    graphviz=graphviz+'''
        raiz->Fila1;
        raiz->Columna1;
        '''
    ''' AQUI ENLAZAMOS LOS NODOS DE LAS CABECERAS DE LAS COLUMNAS'''
    cadena=""
    for c in range(1,int(columna)+1):
        cadena+="Columna"+str(c)+";"
    graphviz=graphviz+'''
    {
    '''
    graphviz=graphviz+'''
    rank=same;raiz;'''+cadena+"}"'''
    '''

    for l in range(1,int(fila)+1):
        for co in range(1,int(columna)+1):
            #pintar=Matriz.buscarPintar(l,co)
            letra=str(Matriz.getEstadoSaludCelda(l,co))
            if letra!=None:
                graphviz=graphviz+'''
                nodo'''+str(l)+'''_'''+str(co)+'''[label=" '''+str(letra)+''' ",fillcolor=white,group='''+str(co+1)+'''];'''
                
            # elif str(ListadoLetras.buscarLetra(l,co))=="B":
            #     graphviz=graphviz+'''
            #         nodo'''+str(l)+'''_'''+str(co)+'''[label=" '''+str(ListadoLetras.buscarLetra(l,co))+''' ",fillcolor=black,group='''+str(co+1)+''',fontcolor=white];'''
            #graphviz=graphviz+'''
            #nodo'''+str(l)+'''_'''+str(co)+'''[label=" '''+str(ListadoLetras.buscarLetra(l,co))+''' ",fillcolor=white,group='''+str(co+1)+'''];'''
    #alineamos fila por fila
    for f in range(1,int(fila)+1):
        graphviz=graphviz+'''
        Fila'''+str(f)+'''->nodo'''+str(f)+'''_'''+str(1)+''';
        {
         '''
        cade=""
        for c in range(1,int(columna)+1):
            cade+=";nodo"+str(f)+"_"+str(c)
        graphviz=graphviz+'''
        rank=same;Fila'''+str(f)+cade+'''
        }
        '''

    #alineamos columnas
    for f in range(1,int(columna)+1):
        graphviz=graphviz+'''
        Columna'''+str(f)+'''->nodo'''+str(1)+'''_'''+str(f)+''';
         '''
    #alineamos el resto de nodos
    for l in range(1,int(fila)+1):
        for c in range(1,int(columna)):
            graphviz=graphviz+'''
            nodo'''+str(l)+'''_'''+str(c)+'''->nodo'''+str(l)+'''_'''+str(c+1)+''';
            '''
    for l in range(1,int(fila)):
        for c in range(1,int(columna)+1):
            graphviz=graphviz+'''
            nodo'''+str(l)+'''_'''+str(c)+'''->nodo'''+str(l+1)+'''_'''+str(c)+''';
            '''
    graphviz=graphviz+'''
        }
        }
        '''

    miArchivo=open('graphviz.dot','w')
    miArchivo.write(graphviz)
    miArchivo.close()
    system('dot -Tpng graphviz.dot -o graphviz.png')
    system('cd ./graphviz.png')
    startfile('graphviz.png')

nuevo = matriz()


nuevo.insertar(1,1,"sano",True,True)
nuevo.insertar(1,2,"sano",True,True)
nuevo.insertar(1,3,"sano",True,True)
nuevo.insertar(2,1,"enferma",True,True)
nuevo.insertar(2,2,"sano",True,True)
nuevo.insertar(2,3,"enferma",True,True)
nuevo.insertar(3,1,"sano",True,True)
nuevo.insertar(3,2,"enferma",True,True)
nuevo.insertar(3,3,"sano",True,True)

nuevo.recorrerFilas()
graficarMatriz(3,3,nuevo)
nuevo.leerCeldasVecinas(2,2)
nuevo.recorrerFilas()

