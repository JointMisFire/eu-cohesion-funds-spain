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
- Grano de la tabla maestra: región NUTS2 × fondo × periodo × año ×
  objetivo temático × métrica financiera.
- Diccionario canónico de regiones en config/regions.csv; todo join pasa
  por ahí.
- Definiciones de métricas en GLOSSARY.md antes de construir visuales.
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

Siguiente paso: notebook 01_exploration (mapeo NUTS, categorías
temáticas entre periodos, definición de "ejecución").

## Nota de entorno
El `python` del PATH por defecto en esta máquina es el alias de
Microsoft Store, no el del entorno conda. Para ejecutar scripts hay que
usar el intérprete del entorno directamente:
`/c/Users/jorge/anaconda3/envs/eu-funds/python.exe`.

## Pendiente de decidir (se resolverá en el notebook 01 contra datos reales)
- Versión NUTS de cada dataset y mapeo entre categorías temáticas de
  ambos periodos.
- Definiciones exactas de "ejecución" según las columnas disponibles.
