def ganador_ronda(rounds, tabla):
    
    res_ganador = 0
    ganador = ""
    
    for name in rounds["scores"]:

        resultado = rounds["scores"][name]["judge_1"] + rounds["scores"][name]["judge_2"] + rounds["scores"][name]["judge_3"]

        tabla[name]["puntaje"] += resultado

        if resultado > tabla[name]["mejor ronda"]:
            tabla[name]["mejor ronda"] = resultado
        
        if resultado > res_ganador:
            res_ganador = resultado
            ganador = name

    print(f" Ganador: {ganador} ({res_ganador} puntos)")

    tabla[ganador]["rondas ganadas"] += 1

    return tabla



def tabla_en_orden(tabla, n_ronda):
    orden = []

    for i in range(5):
        mayor = 0
        name_mayor = ""
        
        for name in tabla:

            if name not in orden:
                
                if tabla[name]["puntaje"] > mayor:
                    mayor = tabla[name]["puntaje"]
                    name_mayor = name
        
        orden.append(name_mayor)
    
    for name in orden:
        print(f"{tabla[name]["nombre"]} | Puntaje: {tabla[name]["puntaje"]} | Rondas ganadas: {tabla[name]["rondas ganadas"]} | Mejor ronda: {tabla[name]["mejor ronda"]} | Promedio: {tabla[name]["puntaje"]/n_ronda:.1f}")
