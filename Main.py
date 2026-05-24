
import heapq

from Tablero import (
    crear_tablero, mostrar_tablero, aplicar_maestro,
    turno_falsos_maestros, es_victoria,
    MAESTROS, NOMBRES,
)
from Jugador import jugar_humano



def movimientos_posibles(senda: list[int]) -> list[dict]:
   
    movs = []
    for idx, val in enumerate(senda):
        if val not in MAESTROS:
            continue
        for opcion in range(4):
            resultado = aplicar_maestro(senda, idx, opcion)
            if resultado is not None and resultado != senda:
                movs.append({
                    "senda_resultado": resultado,
                    "descripcion": f"Maestro {val} ({NOMBRES[val]}) — opción {opcion}",
                    "maestro_val": val,
                    "idx_maestro": idx,
                    "opcion": opcion,
                })
    return movs




def resolver_dijkstra(senda_inicial: list[int], verbose: bool = True
                      ) -> list[dict] | None:
    
    clave = lambda p: tuple(p)

    contador = 0
    heap = [(0, contador, senda_inicial, [])]

    
    dist: dict[tuple, int] = {clave(senda_inicial): 0}

    estados_explorados = 0
    MAX_ESTADOS = 80_000

    while heap:
        costo, _, senda, historial = heapq.heappop(heap)

        estados_explorados += 1
        if verbose and estados_explorados % 5_000 == 0:
            print(f"  ... explorando estado #{estados_explorados}")

        if estados_explorados > MAX_ESTADOS:
            print(f"  ⚠ Límite de {MAX_ESTADOS} estados alcanzado.")
            return None

       
        if dist.get(clave(senda), float("inf")) < costo:
            continue

        
        for mov in movimientos_posibles(senda):
            senda_post_jugador = mov["senda_resultado"]
            paso_jugador = {
                "tipo": "jugador",
                "descripcion": mov["descripcion"],
                "senda": senda_post_jugador,
            }

            
            if es_victoria(senda_post_jugador):
                return historial + [paso_jugador]

          
            senda_post_fm, acciones_fm = turno_falsos_maestros(senda_post_jugador)
            paso_fm = {
                "tipo": "falsos_maestros",
                "descripcion": "FM: " + ("; ".join(acciones_fm) if acciones_fm else "sin efecto"),
                "senda": senda_post_fm,
            }

            nuevo_costo = costo + 1
            k = clave(senda_post_fm)

            
            if nuevo_costo < dist.get(k, float("inf")):
                dist[k] = nuevo_costo
                nuevo_historial = historial + [paso_jugador, paso_fm]
                contador += 1
                heapq.heappush(heap, (nuevo_costo, contador, senda_post_fm, nuevo_historial))

            if es_victoria(senda_post_fm):
                return historial + [paso_jugador, paso_fm]

    return None   



def mostrar_solucion(pasos: list[dict]) -> None:
    
    rondas = sum(1 for p in pasos if p["tipo"] == "jugador")
    print(f"\n  Solución encontrada en {rondas} ronda(s)\n")

    ronda_actual = 0
    for paso in pasos:
        if paso["tipo"] == "jugador":
            ronda_actual += 1
            print(f"{'─'*20} RONDA {ronda_actual} {'─'*20}")
            print(f"\n  JUGADOR → {paso['descripcion']}")
            mostrar_tablero(paso["senda"])

            if es_victoria(paso["senda"]):
                print("\n   ¡VICTORIA! El Aprendiz está junto a la Deidad.")
                break
        else:
            print(f"\n  FALSOS MAESTROS → {paso['descripcion']}")
            mostrar_tablero(paso["senda"])

            if es_victoria(paso["senda"]):
                print("\n   El Aprendiz quedó junto a la Deidad tras el turno de los FM.")
                break

        input("  [Enter para continuar]")




def menu_principal() -> None:
    print("\n" + "═" * 60)
    print("        LA SENDA DEL SACERDOTE")
    print("═" * 60)
    print("  1. Jugar manualmente")
    print("  2. Resolver automáticamente con Dijkstra")
    print("  0. Salir")
    print("─" * 60)

    while True:
        try:
            opcion = int(input("  Elige una opción: "))
            if opcion in (0, 1, 2):
                break
            print("  Opción inválida. Escribe 0, 1 o 2.")
        except ValueError:
            print("  Escribe un número.")

    if opcion == 0:
        print("\n  ¡Hasta pronto!\n")
        return

    if opcion == 1:
        jugar_humano()

    elif opcion == 2:
        print("\n" + "═" * 60)
        print("   DIJKSTRA — Resolviendo la Senda")
        print("═" * 60)

        senda = crear_tablero()
        print("\n  Estado inicial:")
        mostrar_tablero(senda)

        print("\n  Buscando solución con Dijkstra...")
        pasos = resolver_dijkstra(senda, verbose=True)

        if pasos:
            mostrar_solucion(pasos)
        else:
            print("\n  ✗ Dijkstra no encontró solución para esta senda.")
            print("    (Puedes intentar con una nueva partida)\n")

    
    print("\n" + "─" * 60)
    otra = input("  ¿Jugar otra partida? (s/n): ").strip().lower()
    if otra == "s":
        menu_principal()
    else:
        print("\n  ¡Hasta pronto!\n")




if __name__ == "__main__":
    menu_principal()