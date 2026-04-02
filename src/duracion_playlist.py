def analizar_playlist(playlist):
    
    cont_segundos = 0
    segundos_max = 0
    minutos_max = 0
    cancion_max = None
    minutos_min = 999
    segundos_min = 999
    cancion_min = None
    
    for cancion in playlist:
        partes = cancion["duration"].split(":")
        minutos = int(partes[0])
        segundos = int(partes[1])
        
        duracion_segundos = (minutos * 60) + segundos
        
        cont_segundos += duracion_segundos
        
        if minutos > minutos_max:
            minutos_max = minutos
            segundos_max = segundos
            cancion_max = cancion
        elif minutos == minutos_max and segundos > segundos_max:
            minutos_max = minutos
            segundos_max = segundos
            cancion_max = cancion
            
        if minutos < minutos_min:
            minutos_min = minutos
            segundos_min = segundos
            cancion_min = cancion
        elif minutos == minutos_min and segundos < segundos_min:
            minutos_min = minutos
            segundos_min = segundos
            cancion_min = cancion
            
    total_minutos = cont_segundos // 60
    total_segundos = cont_segundos % 60
    
    return {
        "total": f"{total_minutos}m {total_segundos}s",
        "mas_larga": cancion_max,
        "mas_corta": cancion_min
    }
    