
import random

# ─── Constantes ──────────────────────────────────────────────────────────────

MAESTROS      = [5, 7, 8, 9, 10, 12, 13, 14]
FALSOS_M      = [1, 2, 3, 4, 6, 11]
APRENDIZ      = 0
DEIDAD        = 99

NOMBRES = {
    0:  "Aprendiz",
    1:  "Duda",
    2:  "Rencor",
    3:  "Miedo",
    4:  "Pereza",
    5:  "Ejercicio",
    6:  "Cizañoso",
    7:  "Filosofía",
    8:  "Herbolaria",
    9:  "Meditación",
    10: "Oración",
    11: "Envidia",
    12: "Peregrino",
    13: "Magia",
    14: "Cuerpo Astral",
    99: "Deidad",
}

# ─── Tablero ──────────────────────────────────────────────────────────────────

def crear_tablero() -> list[int]:
    """Baraja las 14 cartas y forma la senda: [Aprendiz, ...14 cartas..., Deidad]."""
    cartas = MAESTROS + FALSOS_M          
    random.shuffle(cartas)
    return [APRENDIZ] + cartas + [DEIDAD]


def mostrar_tablero(senda: list[int]) -> None:
    """Imprime la senda con índices, valores y nombres."""
    print("\n" + "─" * 60)
    print(f"{'IDX':>4}  {'VAL':>4}  CARTA")
    print("─" * 60)
    for i, v in enumerate(senda):
        tag = ""
        if v == APRENDIZ:
            tag = "  ← APRENDIZ"
        elif v == DEIDAD:
            tag = "  ← DEIDAD"
        elif v in MAESTROS:
            tag = "  [M]"
        elif v in FALSOS_M:
            tag = "  [FM]"
        print(f"  {i:>2}    {v if v != 99 else '☽':>4}  {NOMBRES[v]}{tag}")
    print("─" * 60)



def aplicar_maestro(senda: list[int], idx_maestro: int, opcion: int) -> list[int] | None:
    """
    Aplica la habilidad del maestro en `idx_maestro` con la `opcion` elegida.
    Devuelve la nueva senda o None si el movimiento no es válido.

    Opciones por maestro:
      5  Ejercicio        0=intercambia con +1, 1=intercambia con +2,
                         2=intercambia con -1, 3=intercambia con -2
      7  Filosofía        0=mueve carta a dist+1 tres espacios adelante,
                         1=mueve carta a dist+2 dos espacios adelante,
                         2=mueve carta a dist+3 un espacio adelante,
                         3=mueve carta a dist-1 tres espacios atrás
      8  Herbolaria       0=retrocede adyacente derecho 2, 1=adelanta adyacente izq 1
      9  Meditación       0=intercambia con +3, 1=intercambia con -3
     10  Oración          0=intercambia con +1, 1=intercambia con -1
     12  Peregrino        0=mueve adyacente der exactamente +2,
                         1=mueve adyacente izq exactamente +2
     13  Magia            0=retrocede adyacente der 3, 1=adelanta adyacente izq 2
     14  Cuerpo Astral    0=intercambia con +4, 1=intercambia con -4
    """
    p = list(senda)
    n = len(p)
    mi = idx_maestro
    v = p[mi]

    def swap(a, b):
        p[a], p[b] = p[b], p[a]

    def mover_carta(desde, desplazamiento):
        """Extrae carta en `desde` y la inserta en desde+desplazamiento."""
        carta = p[desde]
        p.pop(desde)
        destino = max(0, min(desde + desplazamiento, len(p)))
        p.insert(destino, carta)

    if v == 5:   
        deltas = [1, 2, -1, -2]
        if opcion >= len(deltas):
            return None
        t = mi + deltas[opcion]
        if 0 <= t < n:
            swap(mi, t)
            return p
        return None

    elif v == 7:  
        if opcion == 0:   d, dir_ = 1, -1   
        elif opcion == 1: d, dir_ = 2, -1
        elif opcion == 2: d, dir_ = 3, -1
        elif opcion == 3: d, dir_ = 1, +1   
        else: return None
        t = mi + d * (1 if dir_ == -1 else -1)
        if 0 <= t < n:
            mover_carta(t, (4 - d) * dir_)
            return p
        return None

    elif v == 8:  
        if opcion == 0 and mi + 1 < n:
            mover_carta(mi + 1, -2)
            return p
        if opcion == 1 and mi - 1 >= 0:
            mover_carta(mi - 1, +1)
            return p
        return None

    elif v == 9:  
        t = mi + 3 if opcion == 0 else mi - 3
        if 0 <= t < n:
            swap(mi, t)
            return p
        return None

    elif v == 10:  
        t = mi + 1 if opcion == 0 else mi - 1
        if 0 <= t < n:
            swap(mi, t)
            return p
        return None

    elif v == 12:  
        if opcion == 0 and mi + 1 < n:
            mover_carta(mi + 1, +2)
            return p
        if opcion == 1 and mi - 1 >= 0:
            mover_carta(mi - 1, -2)
            return p
        return None

    elif v == 13:
        if opcion == 0 and mi + 1 < n:
            mover_carta(mi + 1, -3)
            return p
        if opcion == 1 and mi - 1 >= 0:
            mover_carta(mi - 1, +2)
            return p
        return None

    elif v == 14:  
        t = mi + 4 if opcion == 0 else mi - 4
        if 0 <= t < n:
            swap(mi, t)
            return p
        return None

    return None


# ─── Turno de Falsos Maestros

def turno_falsos_maestros(senda: list[int]) -> tuple[list[int], list[str]]:
    """
    Ejecuta el turno de todos los falsos maestros en orden 1→2→3→4→6→11.
    Cada FM afecta a la carta adyacente de menor valor.
    Devuelve (nueva_senda, lista_de_acciones).
    """
    p = list(senda)
    acciones = []

    for fm in [1, 2, 3, 4, 6, 11]:
        fi = p.index(fm) if fm in p else -1
        if fi == -1:
            continue

        
        candidatos = []
        if fi > 0 and p[fi - 1] != DEIDAD:
            candidatos.append((p[fi - 1], fi - 1))
        if fi < len(p) - 1 and p[fi + 1] != DEIDAD:
            candidatos.append((p[fi + 1], fi + 1))
        if not candidatos:
            continue
        val_min, idx_min = min(candidatos, key=lambda x: x[0])

        if fm == 1:    
            l, r = fi - 1, fi + 1
            if l >= 0 and r < len(p):
                p[l], p[r] = p[r], p[l]
                acciones.append("Duda intercambió sus adyacentes")
            else:
                paso = 1 if l < 0 else -1
                carta = p.pop(fi)
                p.insert(fi + paso, carta)
                acciones.append(f"Duda se movió (estaba en orilla)")

        elif fm == 2:  
            if val_min != APRENDIZ:
                p.pop(idx_min)
                acciones.append(f"Rencor destruyó carta {val_min} ({NOMBRES[val_min]})")

        elif fm == 3:  
            if val_min != APRENDIZ:
                carta = p.pop(idx_min)
                p.insert(1, carta)
                acciones.append(f"Miedo mandó carta {val_min} ({NOMBRES[val_min]}) al inicio")

        elif fm == 4: 
            if val_min != APRENDIZ:
                carta = p.pop(idx_min)
                nuevo = max(idx_min - 2, 1)
                if nuevo != idx_min - 2:  
                    fi2 = p.index(fm)
                    carta_fm = p.pop(fi2)
                    p.insert(min(fi2 + 1, len(p) - 1), carta_fm)
                    p.insert(idx_min, carta)  
                    acciones.append(f"Pereza no pudo retroceder {val_min}, avanzó ella misma")
                else:
                    p.insert(nuevo, carta)
                    acciones.append(f"Pereza retrocedió carta {val_min} ({NOMBRES[val_min]}) 2 espacios")

        elif fm == 6: 
            if val_min != APRENDIZ:
                ri = p.index(2) if 2 in p else -1
                carta = p.pop(idx_min)
                if val_min == 2:   
                    ap = p.index(APRENDIZ)
                    p.insert(ap + 2, carta)
                    acciones.append("Cizañoso movió Rencor hacia el Aprendiz")
                else:
                    ri2 = p.index(2) if 2 in p else 1
                    p.insert(max(ri2 - 1, 1), carta)
                    acciones.append(f"Cizañoso mandó carta {val_min} ({NOMBRES[val_min]}) ante el Rencor")

        elif fm == 11:  
            if val_min != APRENDIZ:
                ri = p.index(2) if 2 in p else -1
                carta = p.pop(idx_min)
                if val_min == 2: 
                    ap = p.index(APRENDIZ)
                    p.insert(ap + 2, carta)
                    acciones.append("Envidia movió Rencor hacia el Aprendiz")
                else:
                    dir_ = 1 if (ri > idx_min) else -1
                    nuevo = max(1, min(idx_min + dir_ * 2, len(p) - 1))
                    p.insert(nuevo, carta)
                    acciones.append(f"Envidia movió carta {val_min} ({NOMBRES[val_min]}) 2 hacia Rencor")

    return p, acciones




def es_victoria(senda: list[int]) -> bool:
    """El Aprendiz gana si es adyacente (idx+1) a la Deidad."""
    try:
        ai = senda.index(APRENDIZ)
        di = senda.index(DEIDAD)
        return di - ai == 1
    except ValueError:
        return False




if __name__ == "__main__":
    print("=== DEMO: Creación del tablero ===")
    senda = crear_tablero()
    mostrar_tablero(senda)

    print(f"\n¿Victoria desde el estado inicial? {es_victoria(senda)}")
    print("\nAplicando turno de Falsos Maestros de prueba...")
    nueva_senda, acciones = turno_falsos_maestros(senda)
    for a in acciones:
        print(f"  • {a}")
    mostrar_tablero(nueva_senda)