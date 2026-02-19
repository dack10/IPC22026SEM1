from Matriz import matriz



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
nuevo.leerCeldasVecinas(2,2)
nuevo.recorrerFilas()