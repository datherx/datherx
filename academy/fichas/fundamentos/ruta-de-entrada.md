---
titulo: Ruta de entrada: seis fichas en un orden que tiene sentido
slug: ruta-de-entrada
tipo: fundamento
disciplina: Metodología de la investigación
tema: Recorrido inicial sugerido
nivel: inicial
estado: propuesta
fecha_revision: 2027-01-01
resumen: Un orden posible para las primeras seis fichas, con la razón de cada paso y lo que deberías poder hacer al final. Es una sugerencia, no un requisito.
prerrequisitos:
  - Ninguno. No hace falta saber programar ni tener equipo especial.
fundamentos:
  - Un orden ayuda a no perderse, pero no define qué debes aprender
  - Primero el método, después el contenido, después la medición
  - Una disciplina de riesgo se lee distinto que una de cálculo
  - Un caso real enseña lo que una explicación ordenada no muestra
relaciones:
  - prerrequisito:como-usar-academy
  - prerrequisito:investigar-y-verificar
  - relacionado_con:razones-y-fracciones-equivalentes
  - relacionado_con:practica-octava-con-regla
  - relacionado_con:circulacion-y-corazon
  - relacionado_con:dos-versiones-mismo-archivo
fuentes:
  - DatherX Academia (2026-12-13) — Catálogo de fichas — https://datherx.github.io/datherx/academia/catalogo.json
  - DatherX Academia (2026-12-13) — Visión fundacional, secciones 21 y 23 — https://github.com/datherx/datherx/blob/main/academy/vision.md
limites:
  - Esta ruta es una propuesta de quien escribe Academia, no una regla. Si otro orden te funciona, úsalo y dilo.
  - No mide tu nivel ni certifica nada; no hay evaluación automática.
  - Está pensada para las trece fichas que existían el 2026-12-13. Cuando el catálogo crezca, puede quedar corta.
  - El paso 3 usa matemáticas de nivel inicial y el paso 5 toca un tema de salud; ninguno sustituye la escuela ni una consulta médica.
---

## Por qué existe esta ficha

Academia no tiene un orden obligatorio, y eso es a propósito: la visión dice que el futuro de cada persona le pertenece. Pero «sin orden obligatorio» no significa «sin ninguna ayuda»: trece fichas abiertas a la vez pueden paralizar más que orientar.

Esta es **una** ruta posible. Sirve para empezar sin perderte y para ver qué se espera de ti en cada paso. Si la sigues completa, al final deberías poder escribir tu propia ficha; si la abandonas en el paso 2, igual te llevas algo.

## Los seis pasos

### 1. [Cómo usar Academia](como-usar-academy.html) — entender el formato antes que el contenido

**Por qué primero:** cada ficha trae estado (`verificado`, `experiencia`, `simulacion`, `propuesta`), fuentes y límites. Si no sabes leer eso, una propuesta te parecerá un hecho.

**Al terminar deberías poder:** decir qué significa que una ficha esté en estado «propuesta» y por qué esta misma ficha lo está.

### 2. [Investigar antes de asumir](investigar-y-verificar.html) — el método antes del tema

**Por qué segundo:** es la única ficha que sirve para todas las demás. Sin ella, el resto se lee como si fuera cierto porque está escrito.

**Al terminar deberías poder:** tomar una afirmación cualquiera y decir qué evidencia la sostendría y qué la dejaría en duda.

### 3. [Razones y fracciones](razones-y-fracciones-equivalentes.html) — el primer contenido con respuesta comprobable

**Por qué tercero:** aquí ya hay algo que puedes calcular y comprobar tú, sin equipo y sin opinar. Es el primer paso donde «entender» se puede demostrar.

**Al terminar deberías poder:** explicar por qué `6/8` y `9/12` valen lo mismo sin usar la palabra «porque sí», y calcular un precio por unidad.

### 4. [La octava con una regla](practica-octava-con-regla.html) — pasar de calcular a medir

**Por qué cuarto:** el paso 3 se resuelve en el papel; este se resuelve con una regla y algo de cuerda. Aquí aparece lo que el papel no enseña: el error de medición y la herramienta que no alcanza.

**Al terminar deberías poder:** escribir una hipótesis antes de medir y explicar por qué tu resultado no dio exactamente 0,500.

### 5. [Corazón y circulación](circulacion-y-corazon.html) — una disciplina de riesgo, leída con cuidado

**Por qué quinto:** no todas las disciplinas se comprueban con una regla. Esta habla del cuerpo y por eso sus límites importan más: una ficha puede explicar cómo funciona algo sin decirte qué hacer con tu salud.

**Al terminar deberías poder:** distinguir entre «entender cómo late el corazón» y «saber si mi corazón está bien», y notar cuándo una fuente está hablando de otra cosa.

### 6. [Dos versiones, un archivo](dos-versiones-mismo-archivo.html) — un caso real, con el error incluido

**Por qué al final:** los cinco pasos anteriores están ordenados. Este no: es el registro de algo que salió mal y todavía no se resuelve. Cierra la ruta mostrando de dónde sale el material de Academia, que no es de libros sino de construir y equivocarse con evidencia.

**Al terminar deberías poder:** explicar por qué dos copias de un mismo archivo pueden producir un resultado incompleto sin que nada avise.

## Después de la ruta

No hay paso siete. A partir de aquí conviene elegir por interés, no por orden:

- **Si te gustó calcular y medir:** sigue por las conexiones, como [Música, ondas y proporciones](musica-ondas-y-proporciones.html), que usa los pasos 3 y 4 a la vez.
- **Si te interesa cómo funciona un sistema por dentro:** los casos de DatherX muestran decisiones con fecha y commit.
- **Si quieres escribir tu propia ficha:** copia `academy/plantilla.md` y llena los campos. Es la mejor prueba de que entendiste el formato.

## La ruta frente al resto del sitio

Esta ruta se escribió cuando Academia tenía trece fichas. Hoy hay más fichas y el sitio se organiza en seis entradas, pero la idea sigue igual: es una entrada posible, no un requisito.

- **Inicio (`index.html`)** reúne el buscador por texto y disciplina, la página de cada disciplina y el estado general.
- **Aprender (`aprender.html`)** calcula rutas con los prerrequisitos declarados; esta ruta de seis pasos puede servir como calentamiento, pero no reemplaza esa guía.
- **Investigar (`investigar.html`)** ordena preguntas con fuentes y estados, y guarda notas y borradores locales.
- **Prácticas (`practicas.html`)** reúne las prácticas de bajo riesgo y su cuaderno local.
- **Laboratorios (`laboratorios.html`)** presenta **DatherX Códice**, ya publicado: 16 ejercicios interactivos de Informática Nivel 1 que se abren en el navegador. La web publicada necesita internet para abrirse; para usarlo sin conexión se sirve una copia local con `./serve.sh`.
- **Mi aprendizaje (`mi-aprendizaje.html`)** reúne tu progreso y el respaldo general, incluido el avance de Códice si existe.

## La analogía y su límite

Una ruta de seis pasos se parece a un mapa con paradas: ayuda a saber dónde estás. Falla si crees que el mapa es el territorio:

- Otra persona puede necesitar otro orden, o saltarse el paso 3 porque ya lo sabe.
- El mapa está hecho con trece fichas; con cincuenta, las paradas ya no serían estas.
- Llegar al paso 6 no significa haber terminado de aprender nada: significa haber visto cómo se ve el método aplicado.

## Cómo comprobar lo aprendido

1. Antes de empezar, anota en una línea qué esperas encontrar en la ruta. Al terminarla, compara: ¿acertaste?
2. Elige el paso que menos te interesaba y explica, en dos frases, por qué está en esa posición y no en otra.
3. Escribe los pasos que **tú** pondrías en una ruta para alguien de tu edad que nunca ha leído una ficha. Si tu ruta es distinta, es válida: solo tiene que decir por qué.

## Preguntas para seguir explorando

- ¿Qué se pierde al ordenar el conocimiento y qué se gana?
- ¿Debería existir una ruta para cada interés, o basta con una de entrada?
- Si alguien termina la ruta y no puede escribir una ficha, ¿falló la persona o falló la ruta?
