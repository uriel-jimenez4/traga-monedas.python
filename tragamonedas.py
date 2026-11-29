import random
import time

SIMBOLOS = ["🍒", "🍋", "🔔", "⭐"]

# Probabilidad de que salga cada símbolo (⭐ es el más raro)
PESOS = [40, 30, 20, 10]

# Premio (multiplicador de la apuesta) si salen 3 iguales
PREMIOS = {"🍒": 5, "🍋": 10, "🔔": 20, "⭐": 50}


def girar_rodillo():
    return random.choices(SIMBOLOS, weights=PESOS, k=1)[0]


def animacion(apuesta):
    """Muestra una animación de giro y devuelve el resultado final."""
    resultado = [girar_rodillo() for _ in range(3)]

    # Cada rodillo se detiene un poco después que el anterior
    for paso in range(15):
        actual = [
            resultado[i] if paso >= 7 + i * 3 else random.choice(SIMBOLOS)
            for i in range(3)
        ]
        print(f"\r  [ {actual[0]} | {actual[1]} | {actual[2]} ]", end="", flush=True)
        time.sleep(0.12)
    print()
    return resultado


def calcular_premio(resultado, apuesta):
    if resultado[0] == resultado[1] == resultado[2]:
        return apuesta * PREMIOS[resultado[0]], "🎉 ¡JACKPOT! Tres iguales"
    if len(set(resultado)) == 2:
        return apuesta, "👍 Dos iguales: recuperas tu apuesta"
    return 0, "😢 Perdiste"


def main():
    saldo = 100
    print("=" * 36)
    print("   🎰  TRAGAMONEDAS  🎰")
    print("=" * 36)
    print("Premios (3 iguales):")
    for simbolo, mult in PREMIOS.items():
        print(f"  {simbolo} {simbolo} {simbolo}  ->  x{mult}")
    print("  Dos iguales  ->  recuperas tu apuesta")

    while saldo > 0:
        print(f"\n💰 Saldo: ${saldo}")
        entrada = input("Apuesta (o 's' para salir): ").strip().lower()

        if entrada == "s":
            break
        if not entrada.isdigit() or int(entrada) <= 0:
            print("⚠️  Escribe un número válido.")
            continue

        apuesta = int(entrada)
        if apuesta > saldo:
            print("⚠️  No tienes suficiente saldo.")
            continue

        saldo -= apuesta
        resultado = animacion(apuesta)
        premio, mensaje = calcular_premio(resultado, apuesta)
        saldo += premio

        print(mensaje + (f" -> ganas ${premio}" if premio else ""))

    if saldo <= 0:
        print("\n💀 Te quedaste sin dinero. ¡Fin del juego!")
    else:
        print(f"\nTe vas con ${saldo}. ¡Gracias por jugar! 👋")


if __name__ == "__main__":
    main()
