# Banco UV

## Información del proyecto

- Autor: Juan Manuel Cardona Patiño
- Universidad del Valle - Sede Zarzal
- Programa: Tecnología en Desarrollo de Software
- Asignatura: ADA
- Año: 2026

## Descripción

Banco UV es un sistema académico de gestión bancaria
desarrollado en Python y SQLite, que permite administrar
clientes y cuentas bancarias mediante una interfaz de consola.

El proyecto aplica estructuras de datos y algoritmos de
búsqueda y ordenamiento, permitiendo analizar su eficiencia.

## Funcionalidades

- Listar, registrar, consultar y eliminar clientes.
- Registrar y eliminar cuentas bancarias.
- Consultar cuentas y saldos.
- Recorrer listas doblemente enlazadas en ambos sentidos.
- Buscar clientes mediante una lista doblemente enlazada.
- Realizar búsquedas lineales y binarias.
- Comparar tiempos de ejecución y número de comparaciones.
- Ordenar clientes mediante Merge Sort.
- Exportar clientes ordenados a un archivo CSV.

## Tecnologías

- Python 3
- SQLite
- SQL
- CSV
- Git y GitHub

No requiere instalar librerías externas de Python.

## Estructura del proyecto

    proyecto_banco_uv/
    ├── main.py
    ├── busquedas.py
    ├── lista_doble.py
    ├── ordenamiento.py
    ├── exportacion.py
    ├── README.md
    ├── .gitignore
    ├── db/
    │   ├── __init__.py
    │   ├── banco.db
    │   ├── crear_bd.py
    │   ├── operaciones_bd.py
    │   └── sql/
    │       ├── banco_schema.sql
    │       └── banco_datos.sql
    └── salida/
        └── clientes_ordenados.csv

## Ejecución

Desde la carpeta principal del proyecto:

    python main.py

En Git Bash para Windows, si existen problemas con
la entrada interactiva:

    winpty python main.py

Para crear o regenerar la base de datos:

    python db/crear_bd.py

Advertencia: regenerar la base de datos existente
puede eliminar los registros actuales.

## Complejidad temporal

| Algoritmo u operación | Complejidad |
| --- | --- |
| Búsqueda lineal (peor caso) | O(n) |
| Búsqueda binaria (peor caso) | O(log n) |
| Merge Sort | O(n log n) |
| Inserción al final de lista doble | O(1) |
| Recorrido de lista doble | O(n) |
| Búsqueda en lista doble | O(n) |
| Eliminación por búsqueda en lista doble | O(n) |

La búsqueda binaria requiere datos previamente ordenados.
El costo del ordenamiento previo se analiza por separado.

## Resultados de las pruebas

La base de datos contiene 50 clientes y 80 cuentas bancarias.

| Prueba | Comparaciones lineal | Comparaciones binaria |
| --- | --- | --- |
| Cliente existente | 3 | 4 |
| Cliente inexistente | 50 | 6 |

Para el cliente inexistente, la búsqueda binaria realizó
un 88% menos de comparaciones que la búsqueda lineal.

También se verificaron las operaciones de gestión bancaria,
los recorridos de la lista doble, el ordenamiento y la
exportación de 50 clientes a CSV.

## Propósito académico

Proyecto desarrollado para aplicar los conocimientos de
estructuras de datos y análisis de algoritmos en un
sistema de gestión bancaria.
