---
titulo: "Bases de datos relacionales: modelado, SQL, transacciones e índices"
slug: bases-de-datos-relacionales
tipo: disciplina
disciplina: Informática
tema: Modelado relacional, SQL, restricciones, transacciones e índices
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo modelar datos en tablas relacionadas, escribir consultas SQL con JOIN y GROUP BY, proteger la integridad con restricciones, usar transacciones y entender el costo de los índices.
prerrequisitos:
  - Entender tablas y asociaciones clave-valor
  - Manejar la terminal y archivos
  - Comprender claves primarias y búsqueda por clave a nivel básico
fundamentos:
  - El modelo relacional organiza datos en tablas con filas, columnas, llaves y restricciones
  - SQL declara qué datos se quieren obtener con SELECT, JOIN, WHERE y GROUP BY
  - Las restricciones NOT NULL, UNIQUE, CHECK y FOREIGN KEY impiden datos incoherentes
  - Las transacciones agrupan operaciones bajo las propiedades ACID y permiten confirmar o revertir
  - Los índices aceleran búsquedas a cambio de más espacio y trabajo de escritura
relaciones:
  - prerrequisito:representacion-de-datos
  - prerrequisito:tablas-hash
  - prerrequisito:terminal-y-archivos
  - parte_de:informatica-mapa
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:http-y-web-estatica
  - relacionado_con:practica-sql
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:datos-y-ciclo-de-vida
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:privacidad-tecnologia-y-libertades-civiles

fuentes:
  - SQLite — «SELECT» — https://www.sqlite.org/lang_select.html
  - SQLite — «CREATE TABLE» — https://www.sqlite.org/lang_createtable.html
  - SQLite — «Transactions» — https://www.sqlite.org/lang_transaction.html
  - SQLite — «Foreign Key Support» — https://www.sqlite.org/foreignkeys.html
  - SQLite — «Datatypes In SQLite» — https://www.sqlite.org/datatype3.html
  - SQLite — «CREATE INDEX» — https://www.sqlite.org/lang_createindex.html
  - SQLite — «Query Planning» — https://www.sqlite.org/queryplanner.html
  - PostgreSQL — «The SQL Language» (tutorial) — https://www.postgresql.org/docs/current/tutorial-sql.html
  - PostgreSQL — «Transactions» — https://www.postgresql.org/docs/current/tutorial-transactions.html
  - PostgreSQL — «Indexes» — https://www.postgresql.org/docs/current/indexes-intro.html
  - Python Software Foundation — «sqlite3 — DB-API 2.0 interface for SQLite databases» — https://docs.python.org/es/3/library/sqlite3.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Data Management — https://csed.acm.org/data-management/
limites:
  - Los ejemplos usan SQLite 3, una base de datos embebida sin servidor; PostgreSQL y MySQL tienen diferencias de tipos, permisos y administración que se mencionan pero no se enseñan a fondo.
  - No se cubren administración de bases de datos, respaldos a gran escala ni ajuste de rendimiento avanzado; la replicación y los almacenes distribuidos se introducen conceptualmente y se amplían en Computación distribuida y nube.
  - Las prácticas usan datos inventados en una carpeta temporal; no guardes datos personales reales.
  - Las transacciones se explican a nivel introductorio; los niveles de aislamiento y su interacción con la concurrencia se conectan con la ficha de concurrencia y el proyecto.
---

## Objetivo de aprendizaje

Al terminar podrás modelar un problema pequeño con tablas relacionadas, escribir consultas SQL con filtros, uniones y agrupaciones, proteger la integridad con restricciones, revertir operaciones dentro de una transacción y explicar para qué sirve un índice sin abusar de él. También usarás `sqlite3` desde Python con parámetros para evitar inyección SQL.

## El modelo relacional

Una base de datos **relacional** guarda datos en **tablas**: cada fila representa un hecho y cada columna un atributo con un tipo y reglas. El diseño importa porque evita guardar lo mismo en dos lados y mantener información contradictoria.

En el ejemplo de una biblioteca inventada hay tres entidades:

- `socios`: personas que piden libros prestados.
- `libros`: títulos disponibles identificados por ISBN.
- `prestamos`: cada préstamo relaciona un socio con un libro y tiene fechas.

La tabla `prestamos` guarda solo identificadores de socio e ISBN, no el nombre del socio ni el título: esa información vive en sus tablas y se recupera con `JOIN`. Las **llaves primarias** (`socios.id`, `libros.isbn`, `prestamos.id`) identifican filas únicas; las **llaves foráneas** (`prestamos.socio_id`, `prestamos.isbn`) exigen que el valor exista en la tabla referenciada.

Un buen modelado suele cumplir formas normales básicas: cada columna guarda un valor simple (primera forma normal), cada atributo no llave depende de toda la llave primaria (segunda) y no hay dependencias transitivas entre atributos no llave (tercera). No necesitas memorizar definiciones; la idea práctica es **un hecho en un lugar** y relaciones explícitas.

### Superclaves, claves candidatas y claves primarias

En el modelo relacional, una **superclave** es cualquier conjunto de atributos que identifica de forma única cada fila de una tabla. En `socios(id, nombre, correo)`, tanto `{id}` como `{id, nombre}` y `{correo}` (si el correo es único) son superclaves: pueden sobrar atributos y seguir identificando. Una **clave candidata** es una superclave **mínima**: si quitas cualquier atributo deja de ser única. `{id, nombre}` no es candidata porque `{id}` ya identifica; `{id}` y `{correo}` sí pueden serlo.

La **clave primaria** es la clave candidata que el diseñador elige como identificador principal; las demás claves candidatas se declaran con `UNIQUE`. Una clave puede ser **natural** (el correo, el ISBN, la CURP) o **sustituta** (un número autoincremental sin significado de negocio). Las sustitutas son estables si el dato de negocio cambia, pero no impiden duplicados si no se declara la restricción `UNIQUE` sobre la clave natural. Las **claves foráneas** referencian una clave candidata de otra tabla y garantizan integridad referencial; el conjunto de atributos que las forma también debe ser único en la tabla referenciada. Pensar en superclaves y candidatas antes de crear la tabla evita anomalías de actualización y duplicados que después son costosos de limpiar.

## Esquema y datos de ejemplo

Guarda este script como `crear.sql` en una carpeta temporal de tu VM:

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

Crea la base con `rm -f biblioteca.db && sqlite3 biblioteca.db < crear.sql`. La orden `PRAGMA foreign_keys = ON` activa la comprobación de llaves foráneas en esa conexión; en SQLite es necesario activarla en cada conexión nueva, porque por compatibilidad histórica viene desactivada por defecto.

Comprueba los conteos:

```sh
sqlite3 -header -column biblioteca.db \
  "SELECT (SELECT COUNT(*) FROM socios) AS socios,
          (SELECT COUNT(*) FROM libros) AS libros,
          (SELECT COUNT(*) FROM prestamos) AS prestamos;"
```

Resultado:

```text
socios  libros  prestamos
------  ------  ---------
     3       3          4
```

## Consultas con filtros, unión y agrupación

### Préstamos activos con JOIN

Un préstamo está activo si `fecha_devolucion` es `NULL`. Para mostrar el nombre del socio y el título del libro hay que unir tres tablas:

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

Observa `IS NULL` en lugar de `= NULL`: en SQL, comparar con `NULL` usando `=` devuelve un valor desconocido, no verdadero. Para buscar nulos se usa `IS NULL` o `IS NOT NULL`. En fechas guardadas como texto ISO `AAAA-MM-DD`, las comparaciones y el orden funcionan de forma lexicográfica, lo cual es útil; si guardas formatos locales como `10/01/2026`, el orden se vuelve incorrecto.

### Cuántos préstamos tiene cada socio

Para incluir socios sin préstamos se usa `LEFT JOIN`; para agrupar se usa `GROUP BY` y para contar, `COUNT`:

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

### Libros sin préstamo activo

El filtro de la tabla unida va en el `ON` del `LEFT JOIN`, no en el `WHERE`, para no convertir la unión en interna y perder los libros que no tienen préstamo activo:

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

## Restricciones e integridad

Las restricciones declaradas en el esquema son la primera línea de defensa: si un programa intenta guardar un dato inválido, la base lo rechaza aunque el código de la aplicación olvide validarlo. En la práctica anterior se prueban tres casos:

```sh
sqlite3 biblioteca.db "INSERT INTO prestamos (socio_id, isbn, fecha_prestamo) VALUES (99, '978-1', '2026-01-25');"
sqlite3 biblioteca.db "INSERT INTO libros (isbn, titulo, anio) VALUES ('978-9', 'Viejo', 1200);"
sqlite3 biblioteca.db "INSERT INTO socios (nombre, correo) VALUES ('Otra', 'ana@example.invalid');"
```

En SQLite 3.55 con `PRAGMA foreign_keys = ON` en la conexión, los errores son del estilo:

```text
FOREIGN KEY constraint failed
CHECK constraint failed: anio BETWEEN 1450 AND 2100
UNIQUE constraint failed: socios.correo
```

El número de préstamos sigue siendo 4 después de los intentos fallidos. Fíjate en que el primer comando del bloque no incluye `PRAGMA foreign_keys = ON`, así que la llave foránea se comprueba solo si la conexión la tiene activada; si no, SQLite aceptaría el socio 99 y la integridad quedaría rota. Por eso, en Python y en scripts, activa las llaves foráneas en cada conexión.

## Transacciones

Una **transacción** agrupa varias operaciones como una unidad: o se aplican todas o ninguna. El ejemplo clásico es una transferencia entre cuentas: si se resta a una y se suma a otra, no puede quedar a medias si hay un error. Las propiedades que se buscan se resumen en **ACID**: atomicidad, consistencia, aislamiento y durabilidad.

SQLite admite `BEGIN`, `COMMIT`, `ROLLBACK` y `SAVEPOINT`. Prueba en una copia de la base:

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

El préstamo insertado dentro de la transacción desaparece al hacer `ROLLBACK`. Si en lugar de revertir ejecutas `COMMIT`, los cambios quedan permanentes. En Python, `with conexion:` confirma si el bloque termina bien y revierte si lanza una excepción; aun así debes cerrar la conexión al final. Recuerda que las transacciones también tienen costos de bloqueo y aislamiento: dos conexiones que escriben a la vez pueden esperar o fallar por bloqueo; eso se conecta con [Concurrencia y paralelismo](concurrencia-y-paralelismo.html).

## Índices y plan de consulta

Sin índice, para buscar préstamos de un ISBN SQLite puede recorrer toda la tabla. Un **índice** es una estructura ordenada (habitualmente un árbol B) que permite localizar filas por una o varias columnas sin leer todo. En SQLite puedes ver el plan de ejecución con `EXPLAIN QUERY PLAN`:

```sh
sqlite3 biblioteca.db "EXPLAIN QUERY PLAN SELECT * FROM prestamos WHERE isbn = '978-1';"
```

Al principio muestra algo como:

```text
QUERY PLAN
`--SCAN prestamos
```

Después crea un índice y repite:

```sh
sqlite3 biblioteca.db "CREATE INDEX idx_prestamos_isbn ON prestamos(isbn);"
sqlite3 biblioteca.db "EXPLAIN QUERY PLAN SELECT * FROM prestamos WHERE isbn = '978-1';"
```

En SQLite 3.55 el plan cambia a:

```text
QUERY PLAN
`--SEARCH prestamos USING INDEX idx_prestamos_isbn (isbn=?)
```

`SCAN` indica recorrido completo; `SEARCH ... USING INDEX` indica búsqueda aprovechando el índice. Los detalles del plan cambian según la versión y la cantidad de datos, así que lee la idea: comparar antes y después de crear el índice. Los índices no son gratis: ocupan espacio y hacen más lentas las inserciones, actualizaciones y borrados porque hay que actualizar también el índice. Se crean para columnas usadas con frecuencia en filtros, uniones u ordenaciones; no tiene sentido indexar todo ni una columna con dos valores distintos en millones de filas.

## SQL desde Python sin inyección

La biblioteca `sqlite3` de Python permite parametrizar consultas con marcadores `?`. El motor trata cada parámetro como un valor, nunca como código SQL. Prueba en una copia:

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

La salida es:

```text
Eva
None
4
```

La tercera consulta ilustra qué haría una **inyección SQL** si concatenaras texto del usuario en la consulta: `'' OR '1'='1'` es siempre verdadera y devuelve todas las filas. Con `?`, el texto sospechoso se trata como un correo literal y no coincide con nadie. Esta regla aplica a cualquier motor y lenguaje: **parametriza siempre**; si además usas un ORM o un generador de consultas, verifica que no estés concatenando fragmentos no confiables.

## Dentro del gestor de bases de datos

Hasta aquí se usó SQLite como caja que recibe SQL y devuelve filas. Un **DBMS** (*Database Management System*) es un software complejo con varios componentes:

- **Analizador y compilador de consultas:** revisa sintaxis, resuelve nombres de tablas y columnas contra el catálogo y construye un árbol lógico. El **catálogo** o diccionario de datos guarda esquemas, tipos, restricciones, índices y permisos.
- **Planificador y optimizador:** convierte el árbol lógico en un **plan físico** (qué índices usar, en qué orden unir, cómo filtrar). El optimizador basado en costos estima filas y páginas usando estadísticas; por eso `EXPLAIN QUERY PLAN` cambia según los índices y la consulta.
- **Ejecutor:** recorre el plan con operadores (scan, index seek, join, sort, aggregate) y produce el resultado.
- **Gestor de transacciones y recuperación:** controla concurrencia (bloqueos o versiones), registra un **log** de cambios y garantiza atomicidad y durabilidad tras una caída (WAL en SQLite, redo/undo logs en motores de servidor).
- **Gestor de almacenamiento y búfer:** organiza archivos, páginas y espacio libre; mantiene páginas calientes en memoria (buffer pool) y decide cuándo escribirlas. El **motor de almacenamiento** puede ser un árbol B+ para índices, un montículo para tablas o estructuras columnares según el caso.

Dos ideas de diseño atraviesan todo: la **independencia de datos** permite cambiar el esquema físico (índices, archivos, particiones) sin reescribir las aplicaciones, y el **modelo lógico** se mantiene separado del almacenamiento. Las operaciones **CRUD** (*Create, Read, Update, Delete*) son la base de las aplicaciones: `INSERT`, `SELECT`, `UPDATE` y `DELETE`, con `WHERE` para acotar las modificaciones. `UPDATE` o `DELETE` sin `WHERE` afectan todas las filas; por eso conviene probar en transacción y mirar el conteo de filas antes de confirmar.

### Más allá de las tablas: NoSQL, datos distribuidos y MapReduce

No todo son tablas con esquema fijo. Los sistemas **NoSQL** renuncian a parte del rigor relacional para escalar o modelar datos flexibles: **clave-valor** (Redis, DynamoDB), **documentales** (MongoDB, CouchDB), **columnares** (Cassandra, HBase) y **de grafos** (Neo4j). El teorema **CAP** resume que ante una partición de red no se puede tener a la vez consistencia fuerte y disponibilidad total; los sistemas eligen y ofrecen modelos como consistencia eventual o lecturas monotónicas. [Computación distribuida y nube](computacion-distribuida-y-nube.html) desarrolla réplicas, particiones, quórums y **MapReduce**, un modelo de procesamiento por lotes que aplica una función *map* a cada registro y una *reduce* que agrega por clave; los almacenes columnares y los motores distribuidos lo usan para analítica de gran escala.

Los datos **semiestructurados y no estructurados** (JSON, XML, texto, imágenes, logs) caben en documentos, objetos o bases especializadas, no solo en filas y columnas. La elección no es ideológica: una contabilidad bancaria quiere transacciones ACID y restricciones; un catálogo de productos con atributos cambiantes puede preferir documentos; una red social se beneficia de un grafo; un registro de eventos masivo puede usar almacenamiento por columnas. La pregunta es qué consultas, garantías y escala necesita el problema.

## Errores frecuentes

- **Olvidar `PRAGMA foreign_keys = ON` en SQLite.** Cada conexión empieza con las llaves foráneas desactivadas por compatibilidad; sin activarlo, las referencias inválidas pasan.
- **Concatenar entradas del usuario en SQL.** Es la puerta clásica a la inyección SQL; usa parámetros `?` o marcadores con nombre.
- **Usar `float` para dinero.** Los decimales binarios producen errores de redondeo; guarda centavos como enteros o usa un tipo decimal exacto según el motor.
- **Comparar con `= NULL`.** Devuelve desconocido; usa `IS NULL` y `IS NOT NULL`.
- **Escribir el filtro de la tabla derecha en `WHERE` después de un `LEFT JOIN`.** Convierte la unión en interna y elimina las filas sin coincidencia; ponlo en `ON` cuando quieras conservar la tabla izquierda.
- **Dejar transacciones abiertas.** Una conexión que no confirma ni revierte mantiene bloqueos y cambios pendientes; cierra y maneja errores con `try`/`with`.
- **Crear índices sin medir.** Un índice acelera lecturas concretas pero encarece escrituras y ocupa disco; revisa el plan de consulta y mide.
- **Guardar fechas en formatos locales mezclados.** Usa un formato ordenable (ISO 8601) y documenta la zona horaria cuando importe.
- **Confiar en validaciones solo de la interfaz.** Las restricciones de la base y la validación en el servidor protegen los datos aunque otro cliente llame directamente.

## Cómo comprobar lo aprendido

1. Ejecuta el script `crear.sql` y verifica los conteos `3`, `3`, `4`. Si no coinciden, revisa si ejecutaste dos veces las inserciones o si el archivo de base estaba en otra carpeta.
2. Escribe una consulta que muestre los préstamos ya devueltos con nombre de socio y título, ordenados por fecha de devolución. Respuesta esperada: dos filas (`Ana`, `Sistemas operativos`, `2026-01-20` y `Marta`, `Redes`, `2026-01-22`).
3. Prueba un `ROLLBACK` con un préstamo nuevo y comprueba que el conteo vuelve a 4; después repite con `COMMIT` en una base de prueba y observa que queda en 5.
4. Compara `EXPLAIN QUERY PLAN` antes y después de crear un índice sobre `prestamos(isbn)`. Debe aparecer `SEARCH ... USING INDEX`; si no aparece, comprueba que el índice existe y que la consulta filtra por esa columna.
5. Ejecuta el ejemplo de Python en una copia de la base. ¿Qué devuelve la consulta con el parámetro `"? OR '1'='1"`? Respuesta esperada: `None`; si devolviera una fila, estarías concatenando en lugar de parametrizar.
6. Diseña una tabla `multas` que relacione un préstamo con un monto y una fecha. ¿Qué columna sería llave primaria y cuál sería llave foránea? Respuesta esperada: una llave primaria propia para la multa (o el préstamo si hay una multa por préstamo) y una llave foránea a `prestamos(id)`; el monto debería guardarse en centavos enteros.
7. En `socios(id, nombre, correo)`, enumera dos superclaves, una clave candidata que no sea la primaria y explica por qué `{id, nombre}` no es candidata. Respuesta esperada: `{id}`, `{correo}`, `{id, correo}`, `{id, nombre}` son superclaves; `{correo}` es candidata si es única; `{id, nombre}` no es mínima porque `{id}` ya identifica.
8. Nombra dos componentes internos del gestor de bases de datos y qué hace cada uno. Respuesta esperada: planificador/optimizador (elige índices y orden de unión), gestor de transacciones (atomicidad y concurrencia), gestor de almacenamiento/búfer (páginas), entre otros.

Practica todo el flujo en [Práctica — SQL](practica-sql.html) y aplícalo al servicio de la [Práctica — servicio local](practica-servicio-local.html) y al [Proyecto de Nivel 3](proyecto-nivel-3.html), donde la base guarda eventos de seguridad.

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre un índice de una columna y uno compuesto por dos columnas, y por qué importa el orden de las columnas?
- ¿Cómo cambia el diseño de una base si guardas eventos en una tabla cada vez más grande? ¿Qué papel tienen las fechas y los índices?
- ¿Qué niveles de aislamiento existen entre transacciones y qué anomalías evita cada uno?
- ¿Cuándo conviene una base relacional y cuándo otro tipo de almacenamiento, como un archivo de eventos o una base clave-valor?
