import time
from rich import print

def printLyrics():
    #capitan ya saque las rolas filtradas
    lines = [
        ("Del 3-0-8. porte SCAR", 19.79), 
        ("Unidades 4-4, el sector ya toca peinar", 21.58), 
        ("GOET, grupo táctico especial, ¿pues de quién?", 24.43), 
        ("De Tazmania pa' que sepan, ahí nomás", 26.84), 
        ("Pura **** que le rajen, si toca topar, topón", 29.53), 
        ("Cargan cortas con un switch y las largas con un tambor", 32.12), 
        ("Nomás pa' que le calen, los plebes salen con casco", 34.90), 
        ("Entrenamiento isrraelí a matar ****, ya no hay asco", 37.01), 
        ("Traca', en puro pinchi carro sin placas", 39.64), 
        ("Que los cuide Diosito y que me los mate la Flaca", 42.27), 
        ("Comandante Palmita tira reporte del cielo", 44.65),
        ("Nunca se les rajó para cuidar al Dios del Trueno", 47.03),
        ("Calen, traemos con queso pa' las tortillas", 49.73),
        ("Y uno que otro **** los ponemos de rodillas", 52.38),
        ("La doble lavada las traigo para la acción", 55.10),
        ("Desde que tengo memoria no he tenido precaución", 57.01),
        ("Mentías en las viseras cargan en los carros", 59.94),
        ("Y no crean que son pocos, son un **** de ****", 62.37),
        ("Los artesanales pegan rondines por los barrios", 64.77),
        ("Por si se quieren meter los verdes o los contrarios", 67.49),
        ("Del 3-0-8, porte SCAR", 69.83),
        ("Unidades 4-4, el sector ya toca peinar", 71.79),
        ("GOET, grupo táctico especial, ¿pues de quién?", 74.69),
        ("De Tazmania pa' que sepan, ahí nomás", 76.87),
        ("Del 3-0-8, porte SCAR", 79.23),
        ("Unidades 4-4, el sector ya toca peinar", 81.73),
        ("GOET, grupo táctico especial, ¿pues de quién?", 84.74),
        ("De Tazmania pa' que sepan, ahí nomás", 87.18),
        ("G, el grupo se puso a pegar", 89.65),
        ("O, en operación especial", 92.59),
        ("E, especial pa' tira' el SCAR", 94.99),
        ("T de Tazmania, nomás para aclarar", 97.33),
        ("G, el grupo se puso a pegar", 99.96),
        ("O, en operación especial", 102.40),
        ("E, especial pa' tira' el SCAR", 104.88),
        ("T de Tazmania, nomás para aclarar", 107.49),
        ("Siempre al tiro, a nada le hallamos falla", 109.51)
    ]

    first_time = lines[0][1]
    relative_lines = [(text, time - first_time) for text, time in lines]

    start_time = time.time()
    for line, delay in relative_lines:
        while time.time() - start_time < delay:
            time.sleep(0.01)
        print(f"[bold magenta]{line}[/bold magenta]")

# Ejecutar la función
printLyrics()
