

from tablero import (
    crear_tablero, mostrar_tablero, aplicar_maestro,
    turno_falsos_maestros, es_victoria,
    MAESTROS, FALSOS_M, APRENDIZ, DEIDAD, NOMBRES,
)



OPCIONES_MAESTRO = {
    5: [
        "Intercambia con la carta a tu derecha (+1)",
        "Intercambia con la carta 2 posiciones a la derecha (+2)",
        "Intercambia con la carta a tu izquierda (-1)",
        "Intercambia con la carta 2 posiciones a la izquierda (-2)",
    ],
    7: [
        "Mueve la carta a distancia 1 → 3 espacios hacia la Deidad",
        "Mueve la carta a distancia 2 → 2 espacios hacia la Deidad",
        "Mueve la carta a distancia 3 → 1 espacio hacia la Deidad",
        "Mueve la carta a distancia 1 → 3 espacios hacia el Aprendiz",
    ],
    8: [
        "Retrocede la carta adyacente derecha 2 espacios",
        "Adelanta la carta adyacente izquierda 1 espacio",
    ],
    9: [
        "Intercambia con la carta exactamente 3 posiciones a la derecha",
        "Intercambia con la carta exactamente 3 posiciones a la izquierda",
    ],
    10: [
        "Intercambia con la carta adyacente derecha",
        "Intercambia con la carta adyacente izquierda",
    ],
    12: [
        "Mueve la carta adyacente derecha exactamente 2 posiciones adelante",
        "Mueve la carta adyacente izquierda exactamente 2 posiciones atrás",
    ],
    13: [
        "Retrocede la carta adyacente derecha 3 espacios",
        "Adelanta la carta adyacente izquierda 2 espacios",
    ],
    14: [
        "Intercambia con la carta exactamente 4 posiciones a la derecha",
        "Intercambia con la carta exactamente 4 posiciones a la izquierda",
    ],
}



def input_int(prompt: str, minimo: int, maximo: int) -> int:
    """Pide un entero en [minimo, maximo] y repite hasta obtener uno válido."""
    while True:
        try:
            val = int(input(prompt))
            if minimo <= val <= maximo:
                return val
            print(f"  Por favor ingresa un número entre {minimo} y {maximo}.")
        except ValueError:
            print("  Entrada inválida. Escribe un número.")


def maestros_en_senda(senda: list[int]) -> list[int]:
    """Devuelve los índices de la senda donde hay maestros."""
    return [i for i, v in enumerate(senda) if v in MAESTROS]


def elegir_maestro(senda: list[int]) -> int | None:
    """
    Muestra los maestros disponibles y devuelve el índice
    en la senda del maestro elegido por el jugador.
    """
    indices_maestros = maestros_en_senda(senda)
    if not indices_maestros:
        print("  ¡No quedan maestros en la senda!")
        return None

    print("\n  Maestros disponibles:")
    for i, idx in enumerate(indices_maestros):
        val = senda[idx]
        print(f"    {i + 1}. [{idx:>2}] Carta {val:>2} — {NOMBRES[val]}")

    eleccion = input_int(f"  Elige un maestro (1-{len(indices_maestros)}): ", 1, len(indices_maestros))
    return indices_maestros[eleccion - 1]


def elegir_opcion(senda: list[int], idx_maestro: int) -> int:
    """Muestra las opciones del maestro y devuelve la opción elegida (0-indexada)."""
    val = senda[idx_maestro]
    opciones = OPCIONES_MAESTRO.get(val, ["Opción 0", "Opción 1"])

    print(f"\n  Habilidad de {NOMBRES[val]}:")
    for i, desc in enumerate(opciones):
        print(f"    {i + 1}. {desc}")

    eleccion = input_int(f"  Elige una opción (1-{len(opciones)}): ", 1, len(opciones))
    return eleccion - 1




def jugar_humano() -> None:
    """Modo interactivo: el jugador elige sus movimientos ronda a ronda."""
    print("\n" + "═" * 60)
    print("   LA SENDA DEL SACERDOTE — Modo Jugador")
    print("═" * 60)

    senda = crear_tablero()
    ronda = 1

    while True:
        print(f"\n{'─'*20} RONDA {ronda} {'─'*20}")
        mostrar_tablero(senda)

        if es_victoria(senda):
            print("\n ¡VICTORIA! El Aprendiz conectó con la Deidad.")
            print(f"   Completado en {ronda - 1} ronda(s).")
            break

        
        print("\n── TURNO DEL JUGADOR ──")
        idx_maestro = elegir_maestro(senda)
        if idx_maestro is None:
            print("  Sin maestros. No puedes avanzar. Juego terminado.")
            break

        opcion = elegir_opcion(senda, idx_maestro)
        nueva = aplicar_maestro(senda, idx_maestro, opcion)

        if nueva is None:
            print("   Movimiento inválido (la carta destino no existe). Turno perdido.")
        else:
            senda = nueva
            val = senda[idx_maestro] if idx_maestro < len(senda) else "?"
            print(f"  ✓ Movimiento aplicado.")
            mostrar_tablero(senda)

            if es_victoria(senda):
                print("\n ¡VICTORIA! El Aprendiz conectó con la Deidad.")
                print(f"   Completado en {ronda} ronda(s).")
                break

        
        print("\n── TURNO DE FALSOS MAESTROS ──")
        senda, acciones = turno_falsos_maestros(senda)
        if acciones:
            for a in acciones:
                print(f"  • {a}")
        else:
            print("  (ningún falso maestro pudo actuar)")

        if es_victoria(senda):
            print("\n  ...pero los Falsos Maestros perturbaron la senda.")
            print("  El Aprendiz ya no está junto a la Deidad. ¡Continúa!")

        ronda += 1

        
        if ronda > 100:
            print("\n⏹ Se alcanzó el límite de 100 rondas. Partida terminada.")
            break


if __name__ == "__main__":
    jugar_humano()