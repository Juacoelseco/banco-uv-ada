from time import perf_counter


def merge_sort(datos, clave):
    if len(datos) <= 1:
        return datos[:]

    medio = len(datos) // 2

    izquierda = merge_sort(datos[:medio], clave)
    derecha = merge_sort(datos[medio:], clave)

    return mezclar(izquierda, derecha, clave)


def mezclar(izquierda, derecha, clave):
    resultado = []
    i = 0
    j = 0

    while i < len(izquierda) and j < len(derecha):
        if clave(izquierda[i]) <= clave(derecha[j]):
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])

    return resultado


def medir_ordenamiento(datos, clave):
    inicio = perf_counter()
    resultado = merge_sort(datos, clave)
    tiempo = perf_counter() - inicio

    return resultado, tiempo
