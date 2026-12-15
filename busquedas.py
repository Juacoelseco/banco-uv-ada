from time import perf_counter


def busqueda_lineal(clientes, documento):
    comparaciones = 0

    for cliente in clientes:
        comparaciones += 1

        if cliente["documento"] == documento:
            return cliente, comparaciones

    return None, comparaciones


def busqueda_binaria(clientes, documento):
    izquierda = 0
    derecha = len(clientes) - 1
    comparaciones = 0

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        actual = clientes[medio]["documento"]
        comparaciones += 1

        if actual == documento:
            return clientes[medio], comparaciones

        if actual < documento:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return None, comparaciones


def medir_busqueda(algoritmo, clientes, documento):
    inicio = perf_counter()

    resultado, comparaciones = algoritmo(
        clientes, documento
    )

    tiempo = perf_counter() - inicio

    return resultado, comparaciones, tiempo
