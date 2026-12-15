from exportacion import exportar_clientes
from ordenamiento import merge_sort, medir_ordenamiento
from busquedas import busqueda_lineal, busqueda_binaria, medir_busqueda
import math
from lista_doble import cargar_clientes

from db.operaciones_bd import (
    listar_clientes,
    buscar_cliente,
    registrar_cliente,
    eliminar_cliente,
    registrar_cuenta,
    consultar_cuentas,
    eliminar_cuenta
)


def confirmar():
    respuesta = input("Confirma la operacion (s/n): ")
    return respuesta.strip().lower() == "s"


def menu():
    while True:
        print("\n================================")
        print("          BANCO UV")
        print("================================")
        print("1. Listar clientes")
        print("2. Consultar cliente")
        print("3. Registrar cliente")
        print("4. Eliminar cliente")
        print("5. Registrar cuenta")
        print("6. Consultar cuentas y saldos")
        print("7. Eliminar cuenta")
        print("8. Recorrer clientes hacia adelante")
        print("9. Recorrer clientes hacia atras")
        print("10. Buscar cliente en lista doble")
        print("11. Busqueda lineal")
        print("12. Busqueda binaria")
        print("13. Comparar algoritmos de busqueda")
        print("14. Ordenar clientes por documento")
        print("15. Ordenar clientes por nombres y apellidos")
        print("16. Exportar clientes a CSV")
        print("0. Salir")
        print("================================")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            clientes = listar_clientes()

            for cliente in clientes:
                print(
                    cliente["documento"],
                    cliente["nombre"],
                    cliente["apellidos"]
                )

            print("Total de clientes:", len(clientes))

        elif opcion == "2":
            documento = input("Documento: ").strip()
            cliente = buscar_cliente(documento)

            if cliente:
                for campo, valor in cliente.items():
                    print(f"{campo}: {valor}")
            else:
                print("Cliente no encontrado.")

        elif opcion == "3":
            documento = input("Documento: ").strip()
            nombre = input("Nombre: ")
            apellidos = input("Apellidos: ")
            telefono = input("Telefono: ")
            correo = input("Correo: ")

            if confirmar():
                registrar_cliente(
                    documento, nombre, apellidos,
                    telefono, correo
                )
            else:
                print("Operacion cancelada.")

        elif opcion == "4":
            documento = input("Documento: ").strip()
            eliminar_cliente(documento)

        elif opcion == "5":
            documento = input("Documento: ").strip()
            numero = input("Numero de cuenta: ").strip()
            tipo = input("AHORROS o CORRIENTE: ")

            try:
                saldo = float(input("Saldo inicial: "))

                if not math.isfinite(saldo) or saldo < 0:
                    print("Saldo invalido.")
                    continue

                if confirmar():
                    registrar_cuenta(
                        documento, numero, tipo, saldo
                    )
                else:
                    print("Operacion cancelada.")

            except ValueError:
                print("Ingrese un saldo numerico valido.")

        elif opcion == "6":
            documento = input("Documento: ").strip()
            cuentas = consultar_cuentas(documento)

            if cuentas:
                for cuenta in cuentas:
                    print("----------------------------")
                    print("Cuenta:", cuenta["numero_cuenta"])
                    print("Tipo:", cuenta["tipo"])
                    print(f"Saldo: ${cuenta['saldo']:,.2f}")
                    print("Activa:", "Si" if cuenta["activa"] else "No")
            else:
                print("No se encontraron cuentas.")

        elif opcion == "7":
            numero = input("Numero de cuenta: ").strip()
            eliminar_cuenta(numero)

        elif opcion == "8":
            lista = cargar_clientes()

            for cliente in lista.recorrer_adelante():
                print(
                    cliente["documento"],
                    cliente["nombre"],
                    cliente["apellidos"]
                )

            print("Total de nodos:", lista.tamano)

        elif opcion == "9":
            lista = cargar_clientes()

            for cliente in lista.recorrer_atras():
                print(
                    cliente["documento"],
                    cliente["nombre"],
                    cliente["apellidos"]
                )

            print("Total de nodos:", lista.tamano)

        elif opcion == "10":
            lista = cargar_clientes()
            documento = input("Documento: ").strip()
            nodo = lista.buscar(documento)

            if nodo:
                for campo, valor in nodo.cliente.items():
                    print(f"{campo}: {valor}")
            else:
                print("Cliente no encontrado.")


        elif opcion in ("11", "12", "13"):
            documento = input("Documento: ").strip()

            clientes = merge_sort(
                listar_clientes(),
                clave=lambda c: c["documento"]
            )

            algoritmos = []

            if opcion in ("11", "13"):
                algoritmos.append(
                    ("Lineal", busqueda_lineal)
                )

            if opcion in ("12", "13"):
                algoritmos.append(
                    ("Binaria", busqueda_binaria)
                )

            for nombre, algoritmo in algoritmos:
                resultado, comparaciones, tiempo = medir_busqueda(
                    algoritmo, clientes, documento
                )

                print("\nBusqueda", nombre)

                if resultado:
                    for campo, valor in resultado.items():
                        print(f"{campo}: {valor}")
                else:
                    print("Cliente no encontrado.")

                print("Comparaciones:", comparaciones)
                print(f"Tiempo: {tiempo * 1000000:.4f} microsegundos")


        elif opcion in ("14", "15"):
            clientes = listar_clientes()

            if opcion == "14":
                clave = lambda c: c["documento"]
            else:
                clave = lambda c: (
                    c["nombre"].casefold(),
                    c["apellidos"].casefold()
                )

            ordenados, tiempo = medir_ordenamiento(
                clientes, clave
            )

            print("\nOrdenamiento Merge Sort")

            for cliente in ordenados:
                print(
                    cliente["documento"],
                    cliente["nombre"],
                    cliente["apellidos"]
                )

            print("Total de clientes:", len(ordenados))
            print(f"Tiempo: {tiempo * 1000000:.4f} microsegundos")


        elif opcion == "16":
            ruta, total = exportar_clientes()
            print("Archivo generado:", ruta)
            print("Clientes exportados:", total)

        elif opcion == "0":
            print("Gracias por utilizar Banco UV.")
            break

        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    menu()
