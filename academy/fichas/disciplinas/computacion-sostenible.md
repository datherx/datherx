---
titulo: "Computación sostenible: energía, residuos y ciclo de vida"
slug: computacion-sostenible
tipo: disciplina
disciplina: Informática
tema: Impactos ambientales y sociales de la computación, eficiencia energética y e-waste
nivel: inicial
estado: verificado
fecha_revision: 2026-12-29
resumen: Qué huella tienen los dispositivos, las redes y los centros de datos, cómo se mide la eficiencia energética, qué pasa con los residuos electrónicos y qué decisiones de diseño y consumo pueden reducir el impacto sin caer en el lavado verde.
prerrequisitos:
  - Ninguno; ayuda leer Ética, licencias y profesión
fundamentos:
  - Todo dispositivo tiene un ciclo de vida con impactos en cada etapa
  - La mayor parte del consumo ocurre en la fabricación, el uso y el final de vida, no solo al enchufar
  - Medir y reducir consumo es distinto de compensar emisiones
  - Los residuos electrónicos son un problema ambiental y de salud pública
  - El software también influye en la energía que consume el hardware
relaciones:
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:arquitectura-de-computadoras
  - relacionado_con:fiabilidad-y-tolerancia-a-fallos
  - relacionado_con:hci-y-accesibilidad
  - relacionado_con:etica-aplicada-y-teorias-de-la-justicia
  - parte_de:informatica-mapa
fuentes:
  - Naciones Unidas — «Objetivo 12: Producción y consumo responsables» — https://sdgs.un.org/goals/goal12
  - Green Software Foundation — «Software Carbon Intensity Specification» — https://greensoftware.foundation/
  - EPA de Estados Unidos — «Electronics Donation and Recycling» — https://www.epa.gov/recycle/electronics-donation-and-recycling
  - Global E-waste Monitor — https://ewastemonitor.info/
  - Agencia Internacional de Energía — «Data Centres and Data Transmission Networks» — https://www.iea.org/energy-system/buildings/data-centres-and-data-transmission-networks
limites:
  - Es una introducción a los conceptos, no un análisis de ciclo de vida certificado ni una medición de un producto concreto.
  - Las cifras de consumo y generación de residuos varían según la fuente, el año y la región; aquí se usan como órdenes de magnitud.
  - No cubre regulaciones locales de residuos electrónicos ni trámites de reciclaje en cada país.
  - No propone que la tecnología resuelva sola la crisis climática ni sustituye políticas públicas.
---

## Por qué la computación tiene un costo ambiental

Una búsqueda en internet parece inmaterial, pero usa electricidad en tu dispositivo, en la red y en el centro de datos que responde. Un teléfono nuevo requiere minería, agua, transporte y energía antes de llegar a tus manos, y años después se convierte en **residuo electrónico**. La **computación sostenible** estudia esos impactos y busca formas de reducir el daño y de distribuir mejor los beneficios.

El impacto no es solo ambiental. También es social y cultural: quién extrae los minerales, quién fabrica los dispositivos en condiciones precarias, qué regiones reciben los desechos y quién puede acceder a la tecnología.

## El ciclo de vida de un dispositivo

| Etapa | Qué ocurre | Impactos principales |
|---|---|---|
| Extracción | Minería de cobre, litio, oro, coltán | Agua, suelo, emisiones, conflicto social |
| Fabricación | Componentes, ensamble, transporte | Energía, agua, sustancias tóxicas |
| Uso | Electricidad, redes, centros de datos | Emisiones por generación eléctrica |
| Fin de vida | Reparación, reventa, reciclaje o basura | Residuos, lixiviados, pérdida de materiales |

Prestar atención solo al consumo «cuando está encendido» es insuficiente: en muchos productos la fabricación pesa tanto o más que la electricidad de varios años de uso. Por eso **alargar la vida útil** de un equipo (reparar, actualizar, reutilizar) suele ser la medida más efectiva.

## Energía en el uso y centros de datos

Un centro de datos consume electricidad para cómputo, refrigeración y pérdidas. Se suele mencionar el **PUE** (*Power Usage Effectiveness*), que compara la energía total con la que llega a los equipos de cómputo; un PUE más cercano a 1 indica menos desperdicio en refrigeración y suministro. Pero un PUE bajo no dice si la electricidad viene de fuentes renovables ni cuánta energía se usa en total.

La **intensidad de carbono** de la electricidad (gramos de CO₂ equivalente por kWh) depende de la red y del horario. Los alcances de emisiones también importan: **alcance 1** son emisiones directas, **alcance 2** las de la electricidad comprada y **alcance 3** las de proveedores y usuarios. Omitir el alcance 3 hace que muchas empresas parezcan más limpias de lo que son.

## Software, eficiencia y medición

El software decide cuánto trabajo se hace y cuándo. Una consulta que recorre una tabla completa, una página que carga imágenes innecesarias o un servicio que mantiene máquinas prendidas sin uso consumen energía evitable. La **Green Software Foundation** propone hábitos como usar más eficientemente los recursos, consumir electricidad en horas y lugares con menor intensidad de carbono y adaptar el hardware a la demanda.

Medir es parte del trabajo: sin telemetría no se sabe si una optimización ahorra energía o solo la mueve de un lugar a otro. Las métricas energéticas deben declarar sus límites y evitar el **lavado verde**: cambiar un logotipo o plantar árboles no compensa un sistema que multiplica su consumo cada año.

## Residuos electrónicos

El **e-waste** incluye teléfonos, computadoras, periféricos, baterías y electrodomésticos con electrónica. Gran parte se recicla de forma informal, con riesgos para la salud de quienes trabajan y para los ecosistemas. Además se pierden materiales valiosos que podrían reutilizarse.

Las acciones individuales sirven —reparar antes de comprar, donar equipos que funcionan, llevar residuos a puntos limpios, borrar datos antes de deshacerse de un dispositivo—, pero las políticas de las empresas y los gobiernos importan más por su escala.

## Cómo se conecta con otras fichas

[Cómo se mide la fiabilidad](fiabilidad-y-tolerancia-a-fallos.html) ayudaría a entender por qué un equipo que se repara con frecuencia duró más; [Arquitectura de computadoras](arquitectura-de-computadoras.html) explica la jerarquía de memoria y el consumo; [HCI y accesibilidad](hci-y-accesibilidad.html) discute diseñar para que más personas y más años de uso sean posibles.

## Lo que esta ficha no resuelve

- No es un análisis de ciclo de vida de un producto concreto ni una auditoría de emisiones.
- No cubre marcos regulatorios de residuos o de información de sostenibilidad.
- No trata la sostenibilidad de la inteligencia artificial a escala industrial ni el consumo de agua de los centros de datos con cifras actualizadas.
- No convierte la sostenibilidad en una etiqueta: enseña a hacer preguntas sobre qué se mide y qué se oculta.

## Preguntas para seguir explorando

- ¿Qué pasa con tu teléfono viejo cuando dejas de usarlo?
- ¿Por qué un PUE más bajo no garantiza un sistema más sostenible?
- ¿Qué gasto de energía evita un programa bien diseñado? Da un ejemplo concreto.
- ¿En qué se diferencia reducir emisiones de compensarlas?
