# CLAUDE.md — Contexto del proyecto

## Qué es este proyecto
Proyecto de portfolio de análisis de datos: dashboard interactivo sobre la
ejecución de los fondos europeos de cohesión (FEDER/FSE+) en España por
comunidad autónoma, comparando los periodos de programación 2014-2020 y
2021-2027. Es el proyecto estrella de mi portfolio para optar a puestos
junior de análisis de datos: debe demostrar skills técnicas (Python, SQL,
PowerBI, Tableau) conectadas con mi conocimiento de dominio en fondos
europeos.

## Sobre mí
Soy Jorge. Vengo de Periodismo (Universidad Carlos III), curso un Máster
en Business Analytics y tengo un año de experiencia en comunicación
institucional trabajando con fondos FEDER, FSE+ e INTERREG en el Gobierno
de Cantabria. Estoy aprendiendo el flujo de trabajo de Python, Git y
análisis de datos.

## Cómo trabajar conmigo
- Explícame cada archivo que crees y cada comando antes de ejecutarlo.
  Quiero entender el flujo, no solo el resultado.
- Si algo falla, explícame el error antes de corregirlo.
- Sé crítico: si una decisión de análisis o de código es mejorable, dímelo.
- Lenguaje concreto y específico, sin relleno.
- Conversación en español. Código, nombres de columnas, comentarios del
  código y documentación del repo (README) en inglés.

## Entregables
1. Script de descarga de datos (src/fetch_data.py + config/datasets.yaml):
   descarga los CSVs de la plataforma de cohesión a data/raw/ con fecha
   en el nombre del archivo.
2. Notebooks: 01_exploration, 02_cleaning (produce la tabla de hechos y
   dimensiones en modelo estrella, exportadas a data/processed/, con
   validaciones assert al final), 03_analysis.
3. Dashboard en PowerBI (4 páginas: portada con mapa y KPIs, ejecución,
   temática, evolución) y réplica parcial en Tableau Public.
4. Artículo de insights en español (insights/article_es.md) estilo
   periodismo de datos.
5. README.md final en inglés con metodología, capturas y reproducibilidad.

## Fuentes de datos
- Cohesion Open Data Platform (cohesiondata.ec.europa.eu): datasets
  financieros 2014-2020 y 2021-2027.
- Eurostat (PIB regional, geometrías NUTS) e INE como complementarias.

## Decisiones técnicas tomadas
- Entorno: conda ("eu-funds"), environment.yml como fuente de verdad.
- data/raw/ es intocable: toda transformación queda en notebooks/scripts.
- Los CSVs no se versionan en Git; el script de fetch es la reproducibilidad.
- Grano de la tabla maestra (revisado tras 01_exploration): **programa
  (CCI) × prioridad/categoría × año**, no "región × fondo × periodo" como
  se planteó al inicio — los programas nacionales/plurirregionales
  (Plurirregional, AMIF, ISF, EMFAF, Youth Employment, Technical
  Assistance...) no tienen región y varios de ellos coexisten dentro del
  mismo fondo+periodo, así que esa combinación no es clave única. Región,
  fondo y objetivo temático son atributos del CCI/prioridad, resueltos
  vía tablas de dimensión (config/regions.csv, y un crosswalk TO↔PO
  pendiente de construir en 02_cleaning). Detalle exacto de grano por
  periodo aún por cerrar en 02_cleaning (2021-2027 añade dimensiones
  category_code/dimension_type que 2014-2020 no tiene).
- Diccionario canónico de regiones en config/regions.csv (112 filas,
  clave = CCI, no texto libre — hay tildes/typos inconsistentes entre
  periodos, p.ej. "Castilla y León" vs "Castilla y Léon"). Columnas:
  period, cci, source_programme_title, region_type
  (regional/national/thematic), canonical_region_name, nuts2_code.
  Todo join de región pasa por ahí.
- Convención de mapa: el choropleth filtra a region_type=='regional'
  únicamente; KPIs y tablas por fondo/tema usan la tabla completa (todos
  los region_type) para que los totales de España cuadren con cifras
  oficiales. Así es como lo resuelve el propio cohesiondata.ec.europa.eu.
- Definiciones de métricas en GLOSSARY.md (creado, ver raíz del repo)
  antes de construir visuales.
- Rutas relativas siempre.

## Estado actual
Setup inicial completado: estructura de carpetas, entorno conda,
.gitignore, README provisional y repo Git.

Script de descarga completado: config/datasets.yaml + src/fetch_data.py.
Descarga por streaming (los CSVs pesan decenas/cientos de MB), valida
que la respuesta es CSV real (Content-Type + primera línea) antes de
guardar, y nombra los archivos con la fecha de descarga.

Datasets descargados en data/raw/ (no versionados en Git):
- esif_2014_2020_finance_<fecha>.csv (ESIF 2014-2020 Finance
  Implementation Details, id Socrata 99js-gm52): grano
  programa/prioridad/fondo/objetivo temático/año.
- esif_2021_2027_finance_<fecha>.csv (2021-2027 Finances Detailed
  Planned vs Implemented timeseries, id Socrata 3git-md5z): grano
  programa/prioridad/objetivo específico/categoría/ciclo de reporte.
  Nota: las páginas del portal con nombres parecidos ("21-27 finances
  implemented by fund/timeseries") son gráficos, no datasets — su API
  devuelve filas vacías. Este es el dataset real detrás de esos
  gráficos (encontrado vía el campo parent_fxf del catálogo Socrata).

notebooks/01_exploration.ipynb completado y ejecutado (11 celdas de
código, sin errores). Hallazgos principales:
- Ningún dataset trae columna NUTS explícita; región va embebida como
  texto libre en el título del programa, con tildes/typos inconsistentes
  → resuelto con config/regions.csv keyed por CCI.
- Métricas financieras: ambos periodos reportan coste total (UE+nacional);
  el importe solo-UE es un campo derivado (tasa × total), verificado
  exacto en ambos periodos. La tasa viene en unidades distintas:
  porcentaje (0-100) en 2014-2020, fracción (0-1) en 2021-2027.
- 1,168 duplicados exactos en 2021-2027 España, todos con
  category_code=='999' (asistencia técnica a tipo fijo) — seguro
  eliminarlos con drop_duplicates() antes de sumar planned.
- Categorías temáticas NO son mapeables 1:1 entre periodos (11 TO vs
  5-6 PO); solo comparables agregadas vía crosswalk manual (pendiente
  en 02_cleaning). Ojo: pol_obj_code=='1' en 2021-2027 se reutiliza para
  temas de Interior/Migración no relacionados con cohesión.

Siguiente paso: notebook 02_cleaning (construir tabla de hechos +
dimensiones en modelo estrella, aplicar el crosswalk TO↔PO, decidir si
excluir AMIF/BMVI/ISF del alcance FEDER/FSE+, drop_duplicates en la
asistencia técnica a tipo fijo).

## Nota de entorno
El `python` del PATH por defecto en esta máquina es el alias de
Microsoft Store, no el del entorno conda. Para ejecutar scripts hay que
usar el intérprete del entorno directamente:
`/c/Users/jorge/anaconda3/envs/eu-funds/python.exe`.

Kernel de Jupyter "eu-funds" registrado (`python -m ipykernel install
--user --name eu-funds`) para poder ejecutar notebooks con
`jupyter nbconvert --execute` o desde Jupyter normal.
