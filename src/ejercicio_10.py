def calcular_puntaje(scores):
    # recibe los puntajes de una ronda y devuelve un diccionario con el total por cocinero
    resultado = {}
    for cocinero, judge in scores.items():
        total = sum(judge.values())
        resultado[cocinero] = total
        
    return resultado

def buscar_ganador(puntajes_total):
     # devuelve el cocinero con mayor puntaje en la ronda
    return max(puntajes_total.items(), key=lambda elem: elem[1])    
    
def actualizar_tabla(tabla, puntajes_total):
    for cocinero, puntos in puntajes_total.items():
        if cocinero not in tabla:
            tabla[cocinero] = {
                "total": 0,
                "ganadas": 0,
                "mejor": 0,
                "rondas": 0
            }
        tabla[cocinero]["total"] += puntos
        tabla[cocinero]["rondas"] += 1
         
        if puntos > tabla[cocinero]["mejor"]:
            tabla[cocinero]["mejor"] = puntos
        
def imprimir_tabla(tabla):
    for cocinero, datos in tabla.items():
        print(f"{cocinero}: {datos['total']} pts")
        
def imprimir_tabla_final(tabla):
    print("-----------------TABLA DE POSICIONES FINAL-----------------")
    print()
    print("Cocinero  Puntaje  Rondas ganadas  Mejor ronda  Promedio")
    print("--------------------------------------------------------")
    
    ordenados = sorted(tabla.items(), key= lambda elem : elem[1]["total"], reverse=True)
    for cocinero, datos in ordenados:
        promedio = datos["total"] / datos["rondas"]
        
        print(f"{cocinero:<12}{datos["total"]:>}{datos["ganadas"]:>12}{datos["mejor"]:>10}{promedio:>12}")
        print()
        print("--------------------------------------------------------")