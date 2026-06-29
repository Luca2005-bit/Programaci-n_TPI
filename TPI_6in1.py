import random

record_adivina = None


def pausar():
    input("\nPresiona ENTER para continuar...")


def adivina_el_numero():
    global record_adivina

    while True:
        print("\n========== ADIVINA EL NÚMERO ==========")
        print("Escribe SALIR para volver al menú.")
        print("Elige una dificultad:")
        print("1 - Fácil (1 a 10)")
        print("2 - Medio (1 a 50)")
        print("3 - Difícil (1 a 100)")

        dificultad = input("Opción: ").upper()

        if dificultad == "SALIR":
            print("Volviendo al menú...")
            return

        if dificultad == "1":
            minimo, maximo = 1, 10
        elif dificultad == "2":
            minimo, maximo = 1, 50
        elif dificultad == "3":
            minimo, maximo = 1, 100
        else:
            print("Opción inválida.")
            continue

        numero = random.randint(minimo, maximo)
        intentos = 0

        print(f"\nAdivina el número entre {minimo} y {maximo}.")

        while True:
            entrada = input("Tu número: ").upper()

            if entrada == "SALIR":
                print("Volviendo al menú...")
                return

            try:
                intento = int(entrada)
            except ValueError:
                print("Debes ingresar un número.")
                continue

            if intento < minimo or intento > maximo:
                print("Ese número está fuera del rango.")
                continue

            intentos += 1

            if intento < numero:
                print("El número es MÁS GRANDE.")
            elif intento > numero:
                print("El número es MÁS CHICO.")
            else:
                print("\n ¡Felicidades!")
                print(f"Adivinaste el número {numero}.")
                print(f"Lo lograste en {intentos} intentos.")

                if record_adivina is None or intentos < record_adivina:
                    record_adivina = intentos
                    print(" ¡Nuevo récord!")
                else:
                    print(f" Récord actual: {record_adivina} intentos.")
                break

        otra = input("\n¿Quieres jugar otra vez? (S/N): ").upper()
        if otra != "S":
            print("Volviendo al menú...")
            return


def generar_rompecabeza():
    num2 = random.randint(1, 10)
    resultado = random.randint(num2 + 1, num2 + 10)
    faltante = resultado - num2
    return faltante, num2, resultado


def guardar_puntaje(nombre, puntos):
    with open("puntajes.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre} - {puntos} puntos\n")


def rompesumas():
    print("\n--- ROMPECABEZAS DE SUMAS ---")
    print("Escribe SALIR para volver al menú.\n")

    nombre = input("Ingresa tu nombre: ").strip()
    if nombre.upper() == "SALIR":
        print("Volviendo al menú...")
        return
    if nombre == "":
        nombre = "Jugador"

    while True:
        estadisticas = {"correctas": 0, "incorrectas": 0}

        for _ in range(5):
            faltante, num2, resultado = generar_rompecabeza()
            print(f"Completa la suma: __ + {num2} = {resultado}")
            respuesta = input("Ingresa el número faltante: ").upper()

            if respuesta == "SALIR":
                print("Volviendo al menú...")
                return

            try:
                respuesta = int(respuesta)
            except ValueError:
                print("Debés ingresar un número. Se cuenta como incorrecta.\n")
                estadisticas["incorrectas"] += 1
                continue

            if respuesta == faltante:
                print(" ¡Correcto!\n")
                estadisticas["correctas"] += 1
            else:
                print(f" Incorrecto. La respuesta era {faltante}\n")
                estadisticas["incorrectas"] += 1

        print("\n--- ESTADÍSTICAS ---")
        print(f"Correctas: {estadisticas['correctas']}")
        print(f"Incorrectas: {estadisticas['incorrectas']}")
        print("---------------------\n")

        guardar_puntaje(nombre, estadisticas["correctas"])

        otra = input("¿Querés jugar otra vez? (S/N): ").upper()
        if otra != "S":
            print("Volviendo al menú...")
            return


def piedra_papel_tijera():
    while True:
        print("\n====================================")
        print("      PIEDRA, PAPEL O TIJERA")
        print("====================================")
        print("1 - Mejor de 3")
        print("2 - Mejor de 5")
        print("Escribe SALIR para volver al menú")

        modo = input("\nOpción: ").upper()

        if modo == "SALIR":
            print("Volviendo al menú...")
            return

        if modo == "1":
            partidas = 2
        elif modo == "2":
            partidas = 3
        else:
            print("Opción inválida.\n")
            continue

        jugador = 0
        computadora = 0
        opciones = ["PIEDRA", "PAPEL", "TIJERA"]

        while jugador < partidas and computadora < partidas:
            print("\n------------------------------------")
            print(f"Jugador: {jugador} | Computadora: {computadora}")
            print("------------------------------------")

            eleccion = input("Elige Piedra, Papel o Tijera: ").upper()

            if eleccion == "SALIR":
                print("Volviendo al menú...")
                return

            if eleccion not in opciones:
                print("Opción inválida.")
                continue

            pc = random.choice(opciones)
            print(f"\nLa computadora eligió: {pc}")

            if eleccion == pc:
                print("Empate.")
            elif (
                (eleccion == "PIEDRA" and pc == "TIJERA") or
                (eleccion == "PAPEL" and pc == "PIEDRA") or
                (eleccion == "TIJERA" and pc == "PAPEL")
            ):
                print("¡Ganaste esta ronda!")
                jugador += 1
            else:
                print("Perdiste esta ronda.")
                computadora += 1

        if jugador == partidas:
            print("\n ¡FELICIDADES! GANASTE LA PARTIDA.")
        else:
            print("\n LA COMPUTADORA GANÓ LA PARTIDA.")

        otra = input("\n¿Querés jugar otra vez? (S/N): ").upper()
        if otra != "S":
            print("Volviendo al menú...")
            return


def aventura_de_texto():
    print("\n===================================")
    print("      AVENTURA DE TEXTO")
    print("===================================")
    print("Escribe SALIR en cualquier momento para volver al menú.\n")

    nombre = input("¿Cómo te llamas? ").upper()

    if nombre == "SALIR":
        print("Volviendo al menú...")
        return

    print(f"\nBienvenido, {nombre}.")
    print("Te despertás en un bosque oscuro.")
    print("Frente a vos hay dos caminos.")

    while True:
        print("\n1 - Ir por el camino de la izquierda.")
        print("2 - Ir por el camino de la derecha.")

        opcion = input("¿Qué haces?: ").upper()

        if opcion == "SALIR":
            print("Volviendo al menú...")
            return

        if opcion == "1":
            print("\nLlegás a un río.")

            while True:
                print("\n1 - Cruzar el río.")
                print("2 - Seguir caminando por la orilla.")

                opcion2 = input("Elegí: ").upper()

                if opcion2 == "SALIR":
                    print("Volviendo al menú...")
                    return
                elif opcion2 == "1":
                    print("\n La corriente era muy fuerte.")
                    print("Perdiste la aventura.")
                    pausar()
                    return
                elif opcion2 == "2":
                    print("\n Encontraste un puente y un tesoro.")
                    print("¡Ganaste la aventura!")
                    pausar()
                    return
                else:
                    print("Opción inválida.")

        elif opcion == "2":
            print("\nEncontrás una cueva.")

            while True:
                print("\n1 - Entrar a la cueva.")
                print("2 - Escapar corriendo.")

                opcion3 = input("Elegí: ").upper()

                if opcion3 == "SALIR":
                    print("Volviendo al menú...")
                    return
                elif opcion3 == "1":
                    print("\n Había un dragón durmiendo.")
                    print("Lográs robar un cofre y escapás.")
                    print("¡Ganaste la aventura!")
                    pausar()
                    return
                elif opcion3 == "2":
                    print("\n Te perdés en el bosque.")
                    print("Perdiste la aventura.")
                    pausar()
                    return
                else:
                    print("Opción inválida.")
        else:
            print("Opción inválida.")


def mostrar_tablero(tablero):
    print()
    print(f" {tablero[0]} | {tablero[1]} | {tablero[2]}")
    print("---+---+---")
    print(f" {tablero[3]} | {tablero[4]} | {tablero[5]}")
    print("---+---+---")
    print(f" {tablero[6]} | {tablero[7]} | {tablero[8]}")
    print()


def ganador(tablero, jugador):
    combinaciones = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for c in combinaciones:
        if tablero[c[0]] == tablero[c[1]] == tablero[c[2]] == jugador:
            return True
    return False


def tateti():
    while True:
        tablero = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
        turno = "X"

        while True:
            mostrar_tablero(tablero)

            print(f"Turno del jugador {turno}")
            print("Escribe SALIR para volver al menú.")

            posicion = input("Elegí una posición (1-9): ").upper()

            if posicion == "SALIR":
                print("Volviendo al menú...")
                return

            if not posicion.isdigit():
                print("Debés ingresar un número.")
                continue

            posicion = int(posicion)

            if posicion < 1 or posicion > 9:
                print("La posición debe estar entre 1 y 9.")
                continue

            if tablero[posicion - 1] in ["X", "O"]:
                print("Esa casilla ya está ocupada.")
                continue

            tablero[posicion - 1] = turno

            if ganador(tablero, turno):
                mostrar_tablero(tablero)
                print(f" ¡El jugador {turno} ganó!")
                break

            if all(casilla in ["X", "O"] for casilla in tablero):
                mostrar_tablero(tablero)
                print(" ¡Empate!")
                break

            turno = "O" if turno == "X" else "X"

        jugar = input("\n¿Jugar otra partida? (S/N): ").upper()
        if jugar != "S":
            print("Volviendo al menú...")
            return


def quiz_matematicas():
    while True:
        print("\n====================================")
        print("       QUIZ DE MATEMÁTICAS")
        print("====================================")
        print("1 - Fácil")
        print("2 - Medio")
        print("3 - Difícil")
        print("Escribe SALIR para volver al menú.")

        dificultad = input("\nElegí una opción: ").upper()

        if dificultad == "SALIR":
            print("Volviendo al menú...")
            return

        if dificultad == "1":
            minimo, maximo = 1, 10
        elif dificultad == "2":
            minimo, maximo = 10, 50
        elif dificultad == "3":
            minimo, maximo = 50, 100
        else:
            print("Opción inválida.\n")
            continue

        puntaje = 0
        pregunta = 1

        while pregunta <= 10:
            num1 = random.randint(minimo, maximo)
            num2 = random.randint(minimo, maximo)
            operacion = random.choice(["+", "-", "*", "/"])

            if operacion == "/":
                num2 = random.randint(1, maximo)
                resultado = random.randint(1, 10)
                num1 = num2 * resultado
                respuesta_correcta = resultado
            elif operacion == "+":
                respuesta_correcta = num1 + num2
            elif operacion == "-":
                respuesta_correcta = num1 - num2
            else:
                respuesta_correcta = num1 * num2

            print(f"\nPregunta {pregunta}/10")
            respuesta = input(f"{num1} {operacion} {num2} = ").upper()

            if respuesta == "SALIR":
                print("Volviendo al menú...")
                return

            try:
                respuesta = int(respuesta)
            except ValueError:
                print("Debés ingresar un número. Intentá de nuevo la misma pregunta.")
                continue

            if respuesta == respuesta_correcta:
                print(" ¡Correcto!")
                puntaje += 1
            else:
                print(f" Incorrecto. La respuesta era {respuesta_correcta}")

            pregunta += 1

        print("\n====================================")
        print(f"Puntaje final: {puntaje}/10")

        if puntaje == 10:
            print(" ¡Excelente!")
        elif puntaje >= 7:
            print(" ¡Muy bien!")
        elif puntaje >= 5:
            print(" Buen trabajo.")
        else:
            print(" Seguí practicando.")

        print("====================================")

        jugar = input("\n¿Querés volver a jugar? (S/N): ").upper()
        if jugar != "S":
            print("Volviendo al menú...")
            return


def mostrar_menu():
    print("\n****************************************************")
    print("             BIENVENIDOS A 6 IN 1")
    print("****************************************************")
    print("1- ADIVINA EL NÚMERO")
    print("2- ROMPESUMAS")
    print("3- PIEDRA, PAPEL O TIJERA")
    print("4- AVENTURA DE TEXTO")
    print("5- TA TE TI")
    print("6- QUIZ DE MATEMÁTICAS")
    print("0- Salir")
    print("****************************************************")


def main():
    while True:
        mostrar_menu()
        opcion = input("Ingresa tu opción: ").strip()

        if opcion == "1":
            adivina_el_numero()
        elif opcion == "2":
            rompesumas()
        elif opcion == "3":
            piedra_papel_tijera()
        elif opcion == "4":
            aventura_de_texto()
        elif opcion == "5":
            tateti()
        elif opcion == "6":
            quiz_matematicas()
        elif opcion == "0":
            print("****************************************************")
            print("     ¡Gracias por jugar! Hasta luego.")
            print("****************************************************")
            break
        else:
            print("****************************************************")
            print("Opción inválida. Intente nuevamente.")
            print("****************************************************")


if __name__ == "__main__":
    main()
