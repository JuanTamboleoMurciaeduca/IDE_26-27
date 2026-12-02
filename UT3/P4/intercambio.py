libros_por_turno = [4, 11, 12, 8, 11, 10, 13, 5]
umbral_demanda = 10


def total_libros(valores):
    total = 0
    for indice in range(len(valores) - 1):
        total += valores[indice]
    return total


def tramos_alta_demanda(valores, umbral):
    return []


def recuperaciones_tras_bajada(valores, umbral):
    return []


def mostrar_ficha(valores, umbral):
    print("Turnos registrados:", len(valores))
    print("Total de libros:", total_libros(valores))
    print("Umbral de demanda:", umbral)
    print("Indicadores de seguimiento pendientes")


if __name__ == "__main__":
    mostrar_ficha(libros_por_turno, umbral_demanda)
