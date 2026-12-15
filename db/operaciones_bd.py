import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "banco.db"


def conectar():
    conexion = sqlite3.connect(DB_PATH)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def listar_clientes():
    conexion = conectar()

    try:
        clientes = conexion.execute(
            "SELECT * FROM clientes"
        ).fetchall()

        return [dict(cliente) for cliente in clientes]

    finally:
        conexion.close()


def buscar_cliente(documento):
    conexion = conectar()

    try:
        cliente = conexion.execute(
            "SELECT * FROM clientes WHERE documento = ?",
            (documento,)
        ).fetchone()

        return dict(cliente) if cliente else None

    finally:
        conexion.close()


def registrar_cliente(documento, nombre, apellidos,
                      telefono="", correo=""):

    documento = documento.strip()
    nombre = nombre.strip()
    apellidos = apellidos.strip()

    if not documento or not nombre or not apellidos:
        print("Los campos obligatorios no pueden estar vacios.")
        return False

    conexion = conectar()

    try:
        conexion.execute(
            """
            INSERT INTO clientes
            (documento, nombre, apellidos, telefono, correo)
            VALUES (?, ?, ?, ?, ?)
            """,
            (documento, nombre, apellidos, telefono, correo)
        )

        conexion.commit()
        print("Cliente registrado correctamente.")
        return True

    except sqlite3.IntegrityError:
        print("Error: documento duplicado o datos invalidos.")
        return False

    finally:
        conexion.close()


def eliminar_cliente(documento):
    cliente = buscar_cliente(documento)

    if cliente is None:
        print("Cliente no encontrado.")
        return False

    print("Cliente:", cliente["nombre"], cliente["apellidos"])
    print("Tambien se eliminaran sus cuentas bancarias.")

    respuesta = input("Confirma la eliminacion (s/n): ")

    if respuesta.strip().lower() != "s":
        print("Operacion cancelada.")
        return False

    conexion = conectar()

    try:
        conexion.execute(
            "DELETE FROM clientes WHERE documento = ?",
            (documento,)
        )

        conexion.commit()
        print("Cliente eliminado correctamente.")
        return True

    finally:
        conexion.close()


def registrar_cuenta(documento, numero_cuenta, tipo, saldo=0):
    cliente = buscar_cliente(documento)
    tipo = tipo.strip().upper()

    if cliente is None:
        print("Cliente no encontrado.")
        return False

    if tipo not in ("AHORROS", "CORRIENTE"):
        print("Tipo de cuenta invalido.")
        return False

    if saldo < 0 or not numero_cuenta.strip():
        print("Datos de cuenta invalidos.")
        return False

    conexion = conectar()

    try:
        conexion.execute(
            """
            INSERT INTO cuentas
            (cliente_id, numero_cuenta, tipo, saldo)
            VALUES (?, ?, ?, ?)
            """,
            (cliente["id"], numero_cuenta, tipo, saldo)
        )

        conexion.commit()
        print("Cuenta registrada correctamente.")
        return True

    except sqlite3.IntegrityError:
        print("Cuenta duplicada o datos invalidos.")
        return False

    finally:
        conexion.close()


def consultar_cuentas(documento):
    conexion = conectar()

    try:
        cuentas = conexion.execute(
            """
            SELECT cuentas.*
            FROM cuentas
            INNER JOIN clientes
            ON cuentas.cliente_id = clientes.id
            WHERE clientes.documento = ?
            """,
            (documento,)
        ).fetchall()

        return [dict(cuenta) for cuenta in cuentas]

    finally:
        conexion.close()


def eliminar_cuenta(numero_cuenta):
    conexion = conectar()

    try:
        cuenta = conexion.execute(
            "SELECT * FROM cuentas WHERE numero_cuenta = ?",
            (numero_cuenta,)
        ).fetchone()

        if cuenta is None:
            print("Cuenta no encontrada.")
            return False

        print("Cuenta:", cuenta["numero_cuenta"])
        print("Saldo:", cuenta["saldo"])

        respuesta = input("Confirma la eliminacion (s/n): ")

        if respuesta.strip().lower() != "s":
            print("Operacion cancelada.")
            return False

        conexion.execute(
            "DELETE FROM cuentas WHERE numero_cuenta = ?",
            (numero_cuenta,)
        )

        conexion.commit()
        print("Cuenta eliminada correctamente.")
        return True

    finally:
        conexion.close()
