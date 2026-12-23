---
titulo: "Práctica — bases de datos SQL con biblioteca inventada"
slug: practica-sql
tipo: practica
disciplina: Informática
tema: Consultas, restricciones, transacciones, índices y parametrización en SQLite
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Práctica guiada para modelar una biblioteca inventada en SQLite, consultar con JOIN y GROUP BY, comprobar restricciones de integridad, revertir transacciones, comparar planes de consulta con y sin índice y parametrizar SQL desde Python.
prerrequisitos:
  - Haber leído Bases de datos relacionales
  - Manejar la terminal y archivos
  - Tener sqlite3 y Python 3 en una VM, contenedor o carpeta temporal desechable
fundamentos:
  - Un esquema relacional separa socios, libros y préstamos y los relaciona con llaves
  - JOIN combina tablas y GROUP BY resume filas; LEFT JOIN conserva las que no tienen pareja
  - Las restricciones NOT NULL, UNIQUE, CHECK y FOREIGN KEY rechazan datos inválidos
  - Las transacciones permiten revertir cambios con ROLLBACK o confirmarlos con COMMIT
  - EXPLAIN QUERY PLAN muestra si una consulta recorre la tabla o aprovecha un índice
  - Parametrizar consultas con marcadores evita la inyección SQL
relaciones:
  - prerrequisito:bases-de-datos-relacionales
  - prerrequisito:terminal-y-archivos
  - aplicacion_de:bases-de-datos-relacionales
  - parte_de:informatica-mapa
  - relacionado_con:practica-servicio-local
  - relacionado_con:proyecto-nivel-3
fuentes:
  - SQLite — «Command Line Shell For SQLite» — https://www.sqlite.org/cli.html
  - SQLite — «SELECT» — https://www.sqlite.org/lang_select.html
  - SQLite — «CREATE TABLE» — https://www.sqlite.org/lang_createtable.html
  - SQLite — «Transactions» — https://www.sqlite.org/lang_transaction.html
  - SQLite — «Foreign Key Support» — https://www.sqlite.org/foreignkeys.html
  - SQLite — «CREATE INDEX» — https://www.sqlite.org/lang_createindex.html
  - SQLite — «Query Planning» — https://www.sqlite.org/queryplanner.html
  - PostgreSQL — «The SQL Language» (tutorial) — https://www.postgresql.org/docs/current/tutorial-sql.html
  - Python Software Foundation — «sqlite3 — DB-API 2.0 interface for SQLite databases» — https://docs.python.org/es/3/library/sqlite3.html
limites:
  - Práctica de bajo riesgo: se ejecuta en una VM, contenedor o carpeta temporal con datos inventados; no usa sudo ni datos personales.
  - SQLite es una base embebida sin servidor; PostgreSQL y MySQL tienen más tipos, permisos y administración que no se practican aquí.
  - Los resultados mostrados corresponden a SQLite 3.55 en Linux x86-64; la versión puede cambiar detalles de formato o del plan de consulta.
  - No se cubren respaldos, replicación, ajuste de servidores ni transacciones concurrentes entre procesos.
---

## Qué vas a construir

Una base SQLite llamada `biblioteca.db` en una carpeta temporal, con tres tablas relacionadas (`socios`, `libros` y `prestamos`), y una serie de consultas y pruebas:

- Cargar el esquema con restricciones `NOT NULL`, `UNIQUE`, `CHECK` y llaves foráneas.
- Consultar préstamos activos con `JOIN`, contar préstamos por socio con `LEFT JOIN` y `GROUP BY`, y encontrar libros sin préstamo activo.
- Comprobar que la base rechaza un socio inexistente, un año fuera de rango y un correo duplicado.
- Revertir una transacción con `ROLLBACK` y comparar el conteo antes y después.
- Ver el plan de `EXPLAIN QUERY PLAN` antes y después de crear un índice.
- Ejecutar desde Python una inserción y una consulta parametrizadas, y comprobar que un intento de inyección se trata como texto.

Esta práctica aplica [Bases de datos relacionales](bases-de-datos-relacionales.html).

## Materiales y entorno

- Una VM, contenedor o terminal desechable con `sqlite3` y Python 3.
- Terminal y editor de texto.
- Datos inventados escritos por ti; usa correos terminados en `example.invalid`.
- **Nivel de riesgo: bajo.** No uses `sudo` ni conexión a internet.

Prepara la carpeta:

```sh
sqlite3 --version
python3 --version
mkdir -p /tmp/practica-sql
cd /tmp/practica-sql
pwd
```

Si `pwd` no muestra `/tmp/practica-sql`, detente y revisa. Si quieres repasar el aislamiento, lee [Práctica aislada](laboratorio-aislado-verificacion.html). En este ejercicio tampoco debes salir de la carpeta temporal.

## Procedimiento

### Paso 1: crear el esquema y cargar datos

Crea `crear.sql`:

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE socios (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    correo TEXT NOT NULL UNIQUE
);

CREATE TABLE libros (
    isbn TEXT PRIMARY KEY,
    titulo TEXT NOT NULL,
    anio INTEGER NOT NULL CHECK (anio BETWEEN 1450 AND 2100)
);

CREATE TABLE prestamos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    socio_id INTEGER NOT NULL REFERENCES socios(id),
    isbn TEXT NOT NULL REFERENCES libros(isbn),
    fecha_prestamo TEXT NOT NULL,
    fecha_devolucion TEXT
);

INSERT INTO socios (id, nombre, correo) VALUES
    (1, 'Ana', 'ana@example.invalid'),
    (2, 'Luis', 'luis@example.invalid'),
    (3, 'Marta', 'marta@example.invalid');

INSERT INTO libros (isbn, titulo, anio) VALUES
    ('978-1', 'Sistemas operativos', 2020),
    ('978-2', 'Bases de datos', 2021),
    ('978-3', 'Redes', 2019);

INSERT INTO prestamos (socio_id, isbn, fecha_prestamo, fecha_devolucion) VALUES
    (1, '978-1', '2026-01-10', NULL),
    (2, '978-1', '2026-01-12', '2026-01-20'),
    (2, '978-2', '2026-01-15', NULL),
    (3, '978-3', '2026-01-18', '2026-01-22');
```

Crea la base y carga el script:

```sh
rm -f biblioteca.db
sqlite3 biblioteca.db < crear.sql
```

Comprueba los conteos:

```sh
sqlite3 -header -column biblioteca.db \
  "SELECT (SELECT COUNT(*) FROM socios) AS socios,
          (SELECT COUNT(*) FROM libros) AS libros,
          (SELECT COUNT(*) FROM prestamos) AS prestamos;"
```

La salida esperada es:

```text
socios  libros  prestamos
------  ------  ---------
     3       3          4
```

`PRAGMA foreign_keys = ON` activa la comprobación de llaves foráneas en esa conexión; en SQLite hay que activarla en cada conexión nueva, porque por compatibilidad histórica viene desactivada por defecto. Si el archivo del script no se ejecuta con la conexión correcta, las llaves foráneas no se comprobarán.

### Paso 2: consultas con JOIN y GROUP BY

**Préstamos activos.** Un préstamo está activo si `fecha_devolucion` es `NULL`. Para mostrar el nombre del socio y el título del libro hay que unir tres tablas:

```sh
sqlite3 -header -column biblioteca.db \
  "SELECT p.id, s.nombre, l.titulo, p.fecha_prestamo
   FROM prestamos AS p
   JOIN socios AS s ON s.id = p.socio_id
   JOIN libros AS l ON l.isbn = p.isbn
   WHERE p.fecha_devolucion IS NULL
   ORDER BY p.fecha_prestamo;"
```

Resultado:

```text
id  nombre        titulo         fecha_prestamo
--  ------  -------------------  --------------
 1  Ana     Sistemas operativos  2026-01-10
 3  Luis    Bases de datos       2026-01-15
```

Observa `IS NULL` en lugar de `= NULL`: en SQL, comparar con `NULL` usando `=` no da verdadero. Para buscar nulos se usa `IS NULL` o `IS NOT NULL`. Las fechas en formato ISO `AAAA-MM-DD` se ordenan correctamente como texto.

**Préstamos por socio.** Para incluir socios sin préstamos se usa `LEFT JOIN`; para agrupar, `GROUP BY`; para contar, `COUNT`:

```sh
sqlite3 -header -column biblioteca.db \
  "SELECT s.nombre, COUNT(p.id) AS prestamos
   FROM socios AS s
   LEFT JOIN prestamos AS p ON p.socio_id = s.id
   GROUP BY s.id, s.nombre
   ORDER BY prestamos DESC, s.nombre;"
```

Resultado:

```text
nombre  prestamos
------  ---------
Luis            2
Ana             1
Marta           1
```

**Libros sin préstamo activo.** El filtro de la tabla unida va en el `ON` del `LEFT JOIN`, no en el `WHERE`, para no convertir la unión en interna:

```sh
sqlite3 -header -column biblioteca.db \
  "SELECT l.titulo
   FROM libros AS l
   LEFT JOIN prestamos AS p
     ON p.isbn = l.isbn AND p.fecha_devolucion IS NULL
   WHERE p.id IS NULL;"
```

Resultado:

```text
titulo
------
Redes
```

### Paso 3: comprobar las restricciones

Prueba tres inserciones inválidas en conexiones con llaves foráneas activas:

```sh
sqlite3 biblioteca.db \
  "PRAGMA foreign_keys = ON; INSERT INTO prestamos (socio_id, isbn, fecha_prestamo) VALUES (99, '978-1', '2026-01-25');"
sqlite3 biblioteca.db \
  "INSERT INTO libros (isbn, titulo, anio) VALUES ('978-9', 'Viejo', 1200);"
sqlite3 biblioteca.db \
  "INSERT INTO socios (nombre, correo) VALUES ('Otra', 'ana@example.invalid');"
```

Los mensajes contienen, respectivamente:

```text
FOREIGN KEY constraint failed
CHECK constraint failed: anio BETWEEN 1450 AND 2100
UNIQUE constraint failed: socios.correo
```

El número de préstamos sigue siendo 4:

```sh
sqlite3 biblioteca.db "SELECT COUNT(*) FROM prestamos;"
```

Si la primera inserción se hubiera aceptado, revisa que hayas puesto `PRAGMA foreign_keys = ON;` en la misma conexión. Ojo: si pruebas el socio 99 **sin** la pragma, SQLite puede aceptarlo y romper la integridad; no dejes esa prueba en tu base definitiva.

### Paso 4: transacción con ROLLBACK

Una **transacción** agrupa operaciones: o se aplican todas o ninguna. En una copia de la base, prueba a insertar un préstamo y revertir:

```sh
cp biblioteca.db prueba_tx.db
sqlite3 prueba_tx.db <<'SQL'
PRAGMA foreign_keys = ON;
BEGIN;
INSERT INTO prestamos (socio_id, isbn, fecha_prestamo) VALUES (3, '978-1', '2026-01-25');
SELECT 'dentro', COUNT(*) FROM prestamos;
ROLLBACK;
SELECT 'despues', COUNT(*) FROM prestamos;
SQL
```

La salida es:

```text
dentro|5
despues|4
```

El préstamo desaparece al revertir. Si en lugar de `ROLLBACK` usas `COMMIT`, los cambios quedan permanentes. En Python, `with conexion:` confirma si el bloque termina bien y revierte si hay una excepción.

### Paso 5: índice y plan de consulta

Sin índice, para buscar préstamos de un ISBN SQLite puede recorrer toda la tabla. Mira el plan:

```sh
sqlite3 biblioteca.db \
  "EXPLAIN QUERY PLAN SELECT * FROM prestamos WHERE isbn = '978-1';"
```

Al inicio se ve algo como:

```text
QUERY PLAN
`--SCAN prestamos
```

Crea un índice y repite:

```sh
sqlite3 biblioteca.db \
  "CREATE INDEX idx_prestamos_isbn ON prestamos(isbn);"
sqlite3 biblioteca.db \
  "EXPLAIN QUERY PLAN SELECT * FROM prestamos WHERE isbn = '978-1';"
```

El plan cambia a:

```text
QUERY PLAN
`--SEARCH prestamos USING INDEX idx_prestamos_isbn (isbn=?)
```

`SCAN` indica recorrido completo; `SEARCH ... USING INDEX` indica búsqueda aprovechando el índice. El plan exacto puede variar según la versión y la cantidad de filas; lo importante es comparar antes y después. Un índice acelera lecturas concretas, pero ocupa espacio y hace más lentas las inserciones, actualizaciones y borrados porque también hay que actualizarlo.

### Paso 6: SQL desde Python con parámetros

Crea una copia más para no mezclar con los datos anteriores:

```sh
cp biblioteca.db biblioteca_python.db
```

Crea `consulta.py`:

```python
import sqlite3

conexion = sqlite3.connect("biblioteca_python.db")
conexion.execute("PRAGMA foreign_keys = ON")
with conexion:
    conexion.execute(
        "INSERT INTO socios (nombre, correo) VALUES (?, ?)",
        ("Eva", "eva@example.invalid"),
    )
fila = conexion.execute(
    "SELECT nombre FROM socios WHERE correo = ?", ("eva@example.invalid",)
).fetchone()
print(fila[0])  # Eva

intento = "' OR '1'='1"
print(conexion.execute("SELECT nombre FROM socios WHERE correo = ?", (intento,)).fetchone())  # None
print(conexion.execute("SELECT COUNT(*) FROM socios WHERE correo = '' OR '1'='1'").fetchone()[0])  # 4
conexion.close()
```

Ejecuta `python3 consulta.py`. La salida es:

```text
Eva
None
4
```

La tercera consulta ilustra qué haría una **inyección SQL** si concatenaras texto del usuario en la consulta: `'' OR '1'='1'` es siempre verdadera y devuelve todas las filas. Con `?`, el texto sospechoso se trata como un correo literal y no coincide con nadie. Parametriza siempre, incluso en consultas que parezcan internas.

### Paso 7: reto adicional

Diseña una tabla `multas` que relacione un préstamo con un monto (en centavos, entero) y una fecha. Pistas: una llave primaria propia para la multa o usar el préstamo si hay una multa por préstamo, llave foránea a `prestamos(id)`, monto `INTEGER NOT NULL CHECK (monto > 0)`. Crea la tabla en una base de prueba, inserta una multa válida, intenta insertar una con préstamo inexistente y comprueba que falla. Guarda el SQL y una captura de las salidas.

### Paso 8: limpiar

Sal de la carpeta y borra solo la tuya después de comprobar la ruta:

```sh
cd /tmp
pwd
ls -d /tmp/practica-sql
rm -rf /tmp/practica-sql
[ -d /tmp/practica-sql ] && echo "Aún existe" || echo "Limpieza OK"
```

Si `pwd` no es `/tmp` o la ruta no coincide exactamente, no borres nada.

## Evidencia que debes guardar

1. `crear.sql` y `consulta.py`.
2. La salida de los conteos, las tres consultas de `JOIN`/`GROUP BY` y los tres mensajes de restricción.
3. La salida de la transacción con `ROLLBACK` (`dentro|5` y `despues|4`).
4. La salida de `EXPLAIN QUERY PLAN` antes y después del índice.
5. La salida de `python3 consulta.py` y una explicación breve de por qué `?` evita la inyección.
6. El SQL de tu reto de `multas` y su prueba de llave foránea, si lo hiciste.

Puedes guardar el registro en [Laboratorios](laboratorios.html) o en [Mi aprendizaje](mi-aprendizaje.html); esos datos quedan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| Esquema creado con las tres tablas y los datos de ejemplo | 15 |
| Consultas con `JOIN`, `LEFT JOIN`, `GROUP BY` e `IS NULL` correctas | 25 |
| Restricciones comprobadas con mensajes de error claros | 15 |
| Transacción con `ROLLBACK` y conteos `5` y `4` | 15 |
| Índice creado y plan comparado antes y después | 15 |
| Ejecución desde Python parametrizada y explicación de la inyección | 10 |
| Evidencia completa y limpieza verificada | 5 |

La rúbrica es de autoevaluación; no es una calificación oficial. Para continuar, aplica lo aprendido en [Práctica — servicio local](practica-servicio-local.html) y en el [Proyecto de Nivel 3](proyecto-nivel-3.html), donde SQLite guarda eventos y se protege con validación y transacciones.
