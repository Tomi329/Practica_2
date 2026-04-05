import modulos

def programa():
    rounds = [
        {
            'theme': 'Entrada',
            'scores': {
                'Valentina': {'judge_1': 8, 'judge_2': 7,
    'judge_3': 9},
                'Mateo': {'judge_1': 7, 'judge_2': 8,
    'judge_3': 7},
                'Camila': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 8},
                'Santiago': {'judge_1': 6, 'judge_2': 7,
    'judge_3': 6},
                'Lucía': {'judge_1': 8, 'judge_2': 8,
    'judge_3': 8},
            }
        },
        {
            'theme': 'Plato principal',
            'scores': {
                'Valentina': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 8},
                'Mateo': {'judge_1': 8, 'judge_2': 7,
    'judge_3': 9},
                'Camila': {'judge_1': 7, 'judge_2': 6,
    'judge_3': 7},
                'Santiago': {'judge_1': 9, 'judge_2': 8,
    'judge_3': 8},
                'Lucía': {'judge_1': 7, 'judge_2': 8,
    'judge_3': 7},
            }
        },
        {
            'theme': 'Postre',
            'scores': {
                'Valentina': {'judge_1': 7, 'judge_2': 8,
    'judge_3': 7},
                'Mateo': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 8},
                'Camila': {'judge_1': 8, 'judge_2': 7,
    'judge_3': 9},
                'Santiago': {'judge_1': 7, 'judge_2': 7,
    'judge_3': 6},
                'Lucía': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 9},
            }
        },
        {
            'theme': 'Cocina internacional',
            'scores': {
                'Valentina': {'judge_1': 8, 'judge_2': 9,
    'judge_3': 9},
                'Mateo': {'judge_1': 7, 'judge_2': 6,
    'judge_3': 7},
                'Camila': {'judge_1': 9, 'judge_2': 8,
    'judge_3': 8},
                'Santiago': {'judge_1': 8, 'judge_2': 9,
    'judge_3': 7},
                'Lucía': {'judge_1': 7, 'judge_2': 7,
    'judge_3': 8},
            }
        },
        {
            'theme': 'Final libre',
            'scores': {
                'Valentina': {'judge_1': 9, 'judge_2': 8,
    'judge_3': 9},
                'Mateo': {'judge_1': 8, 'judge_2': 9,
    'judge_3': 8},
                'Camila': {'judge_1': 7, 'judge_2': 7,
    'judge_3': 7},
                'Santiago': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 9},
                'Lucía': {'judge_1': 8, 'judge_2': 8,
    'judge_3': 7},
            }
        }
    ]

    tabla = {
            "Valentina": {"nombre": "Valentina", "puntaje": 0, "rondas ganadas": 0, "mejor ronda": 0},
            "Mateo": {"nombre": "Mateo", "puntaje": 0, "rondas ganadas": 0, "mejor ronda": 0},
            "Camila": {"nombre": "Camila", "puntaje": 0, "rondas ganadas": 0, "mejor ronda": 0},
            "Santiago": {"nombre": "Santiago", "puntaje": 0, "rondas ganadas": 0, "mejor ronda": 0},
            "Lucía": {"nombre": "Lucia", "puntaje": 0, "rondas ganadas": 0, "mejor ronda": 0}
    }

    for i in range(5):
        
        print(f"""
    Ronda {i + 1} ----- {rounds[i]["theme"]}""")

        tabla = (modulos.ganador_ronda(rounds[i], tabla))

        palabra = "TABLA"
        print(palabra.center(80, '-'))

        modulos.tabla_en_orden(tabla, i+1)