
def calcular_lineas(texto):

    lineas = texto.strip().split("\n")
    cant_lineas = len(lineas)

    return cant_lineas


def calculo_palabras(texto):

    palabras = texto.split()
    cant_palabras = len(palabras)

    return   cant_palabras


def promedio_palabras(texto):
    
    cant_palabras = calculo_palabras(texto)
    cant_lineas = calcular_lineas(texto)
    
    promedio = cant_palabras / cant_lineas

    return  promedio


def lineas_promedio(texto):
    lineas = texto.strip().split("\n")
    promedio = promedio_palabras(texto)
    lista_lineas = []
    for linea in lineas:
        palabras_linea = len(linea.split())
        if palabras_linea > promedio:
            lista_lineas.append((linea, palabras_linea))

    return  lista_lineas
      

