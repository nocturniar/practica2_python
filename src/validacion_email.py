def validando_email(email):
    
    valido = True
    
    if email.count("@") != 1:
        valido = False
    
    if email.startswith("@") or email.endswith("@") or email.startswith("..") or email.endswith(".."):
        valido = False
    
    if valido :
        partes = email.split("@")
        usuario = partes[0]
        dominio = partes[1]
        
        if len(usuario) == 0:
            valido = False
            
        if "." not in dominio:
            valido = False
        else:
            partes_dominio = dominio.split(".")
            if len(partes_dominio[1]) < 2:
                valido = False
    
    return valido