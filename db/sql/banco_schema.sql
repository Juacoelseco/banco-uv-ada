-- =============================================================================
-- Banco UV — Esquema SQLite (tablas en BLANCO)
-- Cómo cargarlo: ver README_sqlite.md
-- =============================================================================

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS cuentas;
DROP TABLE IF EXISTS clientes;

-- Cliente del banco
CREATE TABLE clientes (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    documento     TEXT    NOT NULL UNIQUE,
    nombre        TEXT    NOT NULL,
    apellidos     TEXT    NOT NULL,
    telefono      TEXT,
    correo        TEXT,
    fecha_registro TEXT   NOT NULL DEFAULT (datetime('now', 'localtime'))
);

-- Cuenta bancaria: AHORROS o CORRIENTE (un cliente puede tener varias)
CREATE TABLE cuentas (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id     INTEGER NOT NULL,
    numero_cuenta  TEXT    NOT NULL UNIQUE,
    tipo           TEXT    NOT NULL CHECK (tipo IN ('AHORROS', 'CORRIENTE')),
    saldo          REAL    NOT NULL DEFAULT 0 CHECK (saldo >= 0),
    activa         INTEGER NOT NULL DEFAULT 1 CHECK (activa IN (0, 1)),
    fecha_apertura TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
);

CREATE INDEX idx_cuentas_cliente ON cuentas(cliente_id);
CREATE INDEX idx_cuentas_tipo    ON cuentas(tipo);
CREATE INDEX idx_clientes_doc    ON clientes(documento);
