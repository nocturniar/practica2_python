def encontrar_palabras(texto, palabras_spoiler):
    
    palabras_lista = palabras_spoiler.lower().split(",")

    texto_modificado = texto
    texto_lower = texto.lower() 

    for palabra in palabras_lista:
        palabra = palabra.strip()
        reemplazo = "*" * len(palabra)

        while palabra in texto_lower:
            indice = texto_lower.find(palabra)

            texto_modificado = (
                texto_modificado[:indice] + reemplazo + texto_modificado[indice + len(palabra):]
            )

            texto_lower = (
                texto_lower[:indice] + reemplazo + texto_lower[indice + len(palabra):]
            )

    return texto_modificado
