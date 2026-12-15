import csv
from pathlib import Path
from ordenamiento import merge_sort
from db.operaciones_bd import listar_clientes


def exportar_clientes():
    clientes = listar_clientes()

    ordenados = merge_sort(
        clientes,
        lambda c: c["documento"]
    )

    carpeta = Path("salida")
    carpeta.mkdir(exist_ok=True)

    ruta = carpeta / "clientes_ordenados.csv"

    campos = [
        "id",
        "documento",
        "nombre",
        "apellidos",
        "telefono",
        "correo",
        "fecha_registro"
    ]

    with ruta.open(
        "w", newline="", encoding="utf-8-sig"
    ) as archivo:
        escritor = csv.DictWriter(
            archivo, fieldnames=campos
        )

        escritor.writeheader()
        escritor.writerows(ordenados)

    return ruta, len(ordenados)
