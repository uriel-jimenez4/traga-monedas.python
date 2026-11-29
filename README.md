# traga-monedas.python
# Tragamonedas en Python

Juego de máquina tragamonedas que se juega en la terminal. Empiezas con $100, apuestas, ves girar tres rodillos con animación y ganas según los símbolos que salgan. No usa dinero real.

## ¿Por qué hice este proyecto?

Para practicar Python con un proyecto corto y divertido.

Los retos técnicos que quise resolver fueron:

- **Probabilidades controladas:** que cada símbolo tenga una probabilidad distinta, para que ⭐ sea el más raro y el que más paga.
- **Animación en la terminal:** simular el giro de los rodillos y que se detengan uno después de otro.
- **Entradas seguras:** que el programa no se rompa si el usuario escribe letras, números negativos o apuesta más de lo que tiene.
- **Manejo del saldo:** descontar la apuesta, calcular el premio y terminar la partida cuando se acaba el dinero.

## Cómo ejecutarlo

**Requisitos**

- Python 3. No necesitas instalar librerías: solo usa `random` y `time`, que ya vienen con Python.
- Una terminal que muestre emojis (por ejemplo, Windows Terminal). En el `cmd` clásico de Windows los símbolos pueden verse como cuadritos, pero el juego funciona igual.

**Comando**

```bash
python tragamonedas.py
```

(En Windows, si `python` no funciona, usa `py tragamonedas.py`. Desde Geany también puedes ejecutarlo con F5.)

## Cómo se juega

1. Escribe cuánto quieres apostar (un número entero positivo, no mayor a tu saldo).
2. Los tres rodillos giran y se detienen uno por uno.
3. Se calcula el premio. Para salir, escribe `s`.

| Resultado | Premio |
|---|---|
| 🍒 🍒 🍒 | x5 |
| 🍋 🍋 🍋 | x10 |
| 🔔 🔔 🔔 | x20 |
| ⭐ ⭐ ⭐ | x50 |
| Dos símbolos iguales | Recuperas tu apuesta |
| Ninguno igual | Pierdes la apuesta |

La partida termina si tu saldo llega a $0 o si decides salir.

## Probabilidades y balance

Cada símbolo tiene un peso: 🍒 40, 🍋 30, 🔔 20 y ⭐ 10. Con esos valores, en cada giro hay un 10% de sacar tres iguales, un 60% de sacar exactamente dos iguales y un 30% de perder. Con estos premios, el retorno esperado es de 140% de lo apostado: el juego favorece al jugador, a diferencia de una máquina real.

## Bitácora con IA

### Decisión 1: Símbolos con distinta probabilidad
- **Qué quedó en el código:** una lista de pesos (40, 30, 20, 10) usada con `random.choices`, de modo que ⭐ sea el más raro y tenga el premio más alto.

### Decisión 2: Animación del giro
- **Qué quedó en el código:** una animación de 15 pasos en la que los rodillos se detienen escalonados, con `time.sleep` y `\r` para reescribir la misma línea de la terminal.

### Decisión 3: Validación de apuestas
- **Qué quedó en el código:** el programa rechaza entradas que no sean números, valores en cero o negativos, y apuestas mayores al saldo, y vuelve a preguntar en vez de cerrarse.

### Decisión 4: Sistema de premios
- **Qué quedó en el código:** multiplicadores por símbolo para tres iguales, y devolución de la apuesta cuando salen dos iguales.
