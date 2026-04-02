def calculo_duracion_total(playlist):
    
    cont_segundos = 0
    
    for cancion in playlist:
        partes = cancion["duration"].split(":")
        minutos = int(partes[0])
        segundos = int(partes[1])
        
        duracion_segundos = (minutos * 60) + segundos
        
        cont_segundos += duracion_segundos
        
        total_minutos = cont_segundos // 60
        total_segundos = cont_segundos % 60
    
    return {
        "minutos": total_minutos,
        "segundos": total_segundos
    }
        
        
        