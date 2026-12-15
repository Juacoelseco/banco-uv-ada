"""
Crea banco.db a partir de los scripts SQL.

  python3 crear_bd.py           # esquema + datos de ejemplo
  python3 crear_bd.py --vacia   # solo tablas en blanco
"""

from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

DIR = Path(__file__).resolve().parent
SQL_DIR = DIR / "sql"
DB_PATH = DIR / "banco.db"


def ejecutar_sql(conn: sqlite3.Connection, ruta: Path) -> None:
    script = ruta.read_text(encoding="utf-8")
    conn.executescript(script)


def main() -> None:
    parser = argparse.ArgumentParser(description="Crear banco.db SQLite")
    parser.add_argument(
        "--vacia",
        action="store_true",
        help="Solo crea tablas en blanco (no carga banco_datos.sql)",
    )
    args = parser.parse_args()

    if DB_PATH.exists():
        respuesta = input("Desea reiniciar la base de datos? (s/n): ")

        if respuesta.strip().lower() != "s":
            print("Operacion cancelada.")
            return

        DB_PATH.unlink()
        print(f"Se eliminó {DB_PATH.name} anterior.")

    conn = sqlite3.connect(DB_PATH)
    try:
        ejecutar_sql(conn, SQL_DIR / "banco_schema.sql")
        print("✓ Esquema cargado (clientes, cuentas).")
        if not args.vacia:
            ejecutar_sql(conn, SQL_DIR / "banco_datos.sql")
            print("✓ Datos de ejemplo cargados.")
        else:
            print("✓ BD vacía: puede insertar por teclado con banco_listas_sqlite.py")

        n_cli = conn.execute("SELECT COUNT(*) FROM clientes").fetchone()[0]
        n_cta = conn.execute("SELECT COUNT(*) FROM cuentas").fetchone()[0]
        print(f"Clientes: {n_cli}  |  Cuentas: {n_cta}")
        print(f"Archivo: {DB_PATH}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
