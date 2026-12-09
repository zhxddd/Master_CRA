# Informe 3 — Aprendizaje de modelos difusos desde datos

**Asignatura:** Conocimiento y Razonamiento Aproximado  
**Curso académico:** 2026–2027  
**Autores:** Mario-Robert Sima, Mario Carpena Moreno y Zhuxun Dong

## 1. Objetivo

El proyecto tiene como objetivo aprender un árbol de decisión difuso con FID3.5
que aproxime el comportamiento del Zonificador de Holdridge desarrollado en el
Informe 2. Se utilizan la biotemperatura media anual (ABT) y la precipitación media
anual (APP) como entradas, y las zonas de vida Z01–Z38 como clases de salida.

El informe completo se encuentra en `Informe3_documentation.pdf`.

## 2. Estructura de carpetas

```text
informe3/
├── Informe3_documentation.pdf
├── README.md
├── generate_worldwide_candidates.ipynb
├── generate_dataset.ipynb
├── prepare_data_for_fid.ipynb
├── meteostat_worldwide_1900.csv
├── holdridge_search_locations_expanded.csv
├── estaciones_candidatas_holdridge.csv
├── madrid_record.csv
├── climate_stations.csv
├── labeled_stations.csv
├── rejected_stations.csv
├── location_search_results/
│   ├── candidate_stations.csv
│   ├── climate_stations_locations.csv
│   ├── labeled_stations_locations.csv
│   ├── rejected_stations_locations.csv
│   ├── location_lookup_errors.csv
│   ├── zone_summary_locations.csv
│   ├── labeled_stations_combined.csv
│   └── zone_summary_combined.csv
├── FINAL_search_results/
│   └── FINAL_*.csv
├── additional_search_results/
│   ├── additional_stations.csv
│   ├── labeled_additional_stations.csv
│   ├── rejected_additional_stations.csv
│   └── additional_zone_summary.csv
├── fid_data/
│   ├── ZVHoldridge.dat
│   ├── ZVHoldridge_validation.dat
│   └── ZVHoldridge_test.dat
├── fid_baseline_model/
├── fid_expert_limits_model/
├── fid_higher_gain_model/
├── fid_gain_03_model/
├── fid_pruning_model/
└── fid_pruning_05_model/
```

Las carpetas `.ipynb_checkpoints/` contienen copias automáticas de Jupyter y no
son necesarias para la ejecución. El fichero `.gitkeep` tampoco interviene en
el procesamiento.

### 2.1. Cuadernos de Jupyter

| Cuaderno | Función |
| --- | --- |
| `generate_worldwide_candidates.ipynb` | Descarga los metadatos globales de estaciones de Meteostat y selecciona 1900 estaciones candidatas geográficamente diversas. |
| `generate_dataset.ipynb` | Recopila los datos climáticos mensuales, calcula ABT, APP y PER, filtra los años completos, asigna las etiquetas mediante el Zonificador y construye el conjunto definitivo. |
| `prepare_data_for_fid.ipynb` | Divide los datos, genera los ficheros de entrada y las configuraciones de FID, lee las salidas del ejecutable, calcula métricas y matrices de confusión, y realiza la comparación semántica mediante los puntos medios de los núcleos. |

### 2.2. Datos climáticos

- `meteostat_worldwide_1900.csv`: estaciones candidatas de la búsqueda mundial inicial.
- `holdridge_search_locations_expanded.csv`: 698 ubicaciones de búsqueda utilizadas en las búsquedas dirigidas; las propuestas de ubicaciones se obtuvieron con ayuda de IA generativa.
- `estaciones_candidatas_holdridge.csv`: estaciones candidatas adicionales para mejorar la representación de las zonas.
- `madrid_record.csv`: ejemplo inicial de cálculo de variables climáticas.
- `climate_stations.csv`, `labeled_stations.csv` y `rejected_stations.csv`: resultados de la búsqueda mundial inicial.
- `location_search_results/`: resultados de la búsqueda dirigida (2000–2025, mínimo de 10 años completos). Contiene también el conjunto definitivo `labeled_stations_combined.csv`.
- `FINAL_search_results/`: resultados de la búsqueda alternativa con requisitos históricos menos estrictos (1990–2025, mínimo de 5 años completos). A pesar de su nombre, **no es el conjunto utilizado para entrenar el modelo seleccionado**.
- `additional_search_results/`: resultados de las estaciones adicionales incorporadas a la búsqueda dirigida.

El conjunto definitivo contiene 879 estaciones únicas y representa 37 de las
38 zonas. Se obtiene combinando las 863 estaciones de la búsqueda dirigida con
16 estaciones adicionales no duplicadas.

### 2.3. Ficheros de FID3.5

Los ficheros `.dat` contienen los ejemplos con el formato `ABT APP Zxx 1`.
La primera línea indica el número de ejemplos y de atributos; el último
campo de cada ejemplo representa su peso.

| Fichero en `fid_data/` | Uso | Ejemplos |
| --- | --- | ---: |
| `ZVHoldridge.dat` | Entrenamiento | 528 |
| `ZVHoldridge_validation.dat` | Validación | 172 |
| `ZVHoldridge_test.dat` | Prueba final | 179 |

Cada carpeta `fid_*_model/` contiene la especificación de atributos (`.attrs`),
la plantilla de parámetros (`.template`), el árbol generado (`*_tree.txt`) y
las predicciones de validación (`*_validation.txt`) de una configuración.

| Variante | Carpeta | Máx. ABT/APP | `minGain` | `CF` |
| --- | --- | --- | ---: | ---: |
| A | `fid_baseline_model/` | 10/10 | 0.1 | 0.0 |
| B | `fid_expert_limits_model/` | 7/8 | 0.1 | 0.0 |
| C (seleccionada) | `fid_higher_gain_model/` | 10/10 | 0.2 | 0.0 |
| D | `fid_gain_03_model/` | 10/10 | 0.3 | 0.0 |
| E | `fid_pruning_model/` | 10/10 | 0.2 | 0.2 |
| F | `fid_pruning_05_model/` | 10/10 | 0.2 | 0.5 |

La carpeta `fid_higher_gain_model/` incluye además:

- `ZVHoldridge_higher_gain.attrs.gen`: particiones difusas generadas por FID.
- `par_higher_gain_test.template`: plantilla para la evaluación final.
- `higher_gain_test_tree.txt`: árbol correspondiente a la ejecución de prueba.
- `higher_gain_test.txt`: predicciones sobre los 179 ejemplos de prueba.

## 3. Requisitos y preparación del entorno

Los cuadernos se desarrollaron con Python 3.11.11. La salida de instalación
guardada en `generate_dataset.ipynb` indica Meteostat 2.2.3.

Se necesita Python, Jupyter y las bibliotecas NumPy, pandas, Meteostat,
scikit-learn y Matplotlib. Por ejemplo, desde un entorno virtual o Conda activo:

```bash
python -m pip install "meteostat==2.2.3" numpy pandas scikit-learn matplotlib notebook
```

Se recomienda utilizar el mismo entorno como kernel de Jupyter. No se incluye
un fichero de dependencias con todas las versiones exactas.

Para generar los datos y ejecutar la comparación semántica se requiere el
sistema experto del Informe 2 (`sistemas.py` y `motor_difuso.py`). Para volver
a ejecutar FID se necesita el ejecutable `fid35.exe` de FID3.5, proporcionado
con el software de la asignatura. Estos componentes externos no forman parte
del ZIP del Informe 3.

Los cuadernos esperan que `informe2/` sea una carpeta hermana de `informe3/`:

```text
proyecto/
├── informe2/
│   ├── sistemas.py
│   └── motor_difuso.py
└── informe3/
    ├── generate_dataset.ipynb
    └── ...
```

Conservar la implementación original del Informe 2, sin modificar sus reglas
ni funciones de pertenencia. Abrir la terminal en `informe3/` y lanzar Jupyter:

```bash
jupyter notebook
```

Ejecutar los cuadernos con `informe3/` como directorio de trabajo. Se puede
comprobar la ruta desde una celda:

```python
from pathlib import Path
print(Path.cwd())
```

## 4. Orden de ejecución

Hay dos posibilidades:

- **Reproducir la evaluación con los datos y resultados guardados (recomendado):**
  utilizar directamente los CSV, DAT y salidas de FID incluidos en el ZIP.
  No es necesario volver a descargar los datos climáticos ni entrenar los modelos.
  Continuar en el apartado 4.3.
- **Repetir todo el proceso:** ejecutar los apartados 4.1–4.5 en orden.
  Es necesaria una conexión a Internet para las consultas de Meteostat y una
  instalación de FID3.5. Trabajar sobre una copia de la entrega para conservar
  los resultados originales: las fuentes externas pueden cambiar con el tiempo.

### 4.1. Selección de estaciones candidatas (opcional)

Abrir `generate_worldwide_candidates.ipynb` y ejecutar sus celdas en orden.
El cuaderno descarga `stations.db` si no está presente y genera
`meteostat_worldwide_1900.csv` con semilla 42.

Las listas de ubicaciones dirigidas y de estaciones adicionales ya están
incluidas como CSV. No es necesario regenerar las propuestas de IA.

### 4.2. Recopilación y etiquetado de los datos (opcional)

Abrir `generate_dataset.ipynb` y ejecutar sus celdas en orden. Si las
dependencias ya están instaladas, se puede omitir la primera celda
`%pip install meteostat`.

El cuaderno realiza las siguientes operaciones:

1. Ejemplo preliminar de Madrid y definición de `create_station_record()`.
2. Búsqueda mundial inicial a partir de las 1900 estaciones candidatas.
3. Búsqueda dirigida a partir de las 698 ubicaciones (hasta 10 estaciones por
   ubicación, radio de 150 km y al menos 10 años completos).
4. Búsqueda alternativa con hasta 15 estaciones por ubicación y al menos 5 años
   completos (resultados en `FINAL_search_results/`).
5. Recopilación y etiquetado de las estaciones adicionales.
6. Combinación de las estaciones de la búsqueda dirigida con las adicionales,
   sin duplicar identificadores.

La función `zonify()` de `sistemas.py` asigna la clase experta de cada estación.
El fichero de salida que se emplea en la fase siguiente es:

```text
location_search_results/labeled_stations_combined.csv
```

Si se usan los datos ya incluidos en la entrega, se pueden omitir tanto este
cuaderno como el anterior.

### 4.3. Preparación de los ficheros para el cuaderno de FID

La entrega organiza los ficheros por carpetas, pero el cuaderno
`prepare_data_for_fid.ipynb` y las plantillas de FID emplean rutas relativas
al directorio de trabajo. Para mantener intacta la estructura de la entrega,
se recomienda realizar las operaciones en una copia de la carpeta `informe3/`.

Antes de ejecutar el cuaderno, ejecutar estos comandos en PowerShell desde
la raíz de dicha copia:

```powershell
Copy-Item -Path .\fid_data\*.dat -Destination .

Get-ChildItem -Directory -Filter 'fid_*_model' |
    ForEach-Object {
        Get-ChildItem -LiteralPath $_.FullName -File |
            Copy-Item -Destination .
    }

Copy-Item .\fid_baseline_model\par_baseline.template .\par.template
```

Los dos primeros comandos copian los datos, configuraciones y resultados
guardados al directorio de trabajo. El tercero crea una copia de trabajo
de la plantilla de referencia: el fichero original `par.template` no está
incluido con ese nombre, pero `par_baseline.template` conserva los parámetros
de referencia utilizados por el cuaderno. Las funciones de configuración
sobrescriben los parámetros específicos de cada variante.

Abrir ahora `prepare_data_for_fid.ipynb`. La primera celda carga el CSV
definitivo y reproduce la división en entrenamiento, validación y prueba con
semilla 42. La segunda genera los atributos y los DAT de entrenamiento y
validación. El DAT de prueba ya está incluido en la entrega; para regenerarlo
también, añadir al final de esa celda:

```python
write_fid_data(test_df, "ZVHoldridge_test.dat")
```

Si se utilizan las salidas de FID ya guardadas, se puede ejecutar el cuaderno
en orden sin volver a lanzar el ejecutable. Si se regeneran los datos desde
Meteostat, habrá que volver a ejecutar FID con los nuevos DAT antes de evaluar
las predicciones; no se deben mezclar datos nuevos con predicciones antiguas.

### 4.4. Entrenamiento y validación con FID3.5 (opcional)

El entrenamiento se realiza con el ejecutable externo de FID3.5, no mediante
una llamada automática desde los cuadernos.

Desde el directorio de trabajo preparado en el apartado 4.3, ejecutar en
PowerShell las siguientes órdenes. Sustituir la ruta de ejemplo por la ruta
real de `fid35.exe`:

```powershell
$fid = "C:\ruta\FID35\fid35.exe"

# A: configuración de referencia
& $fid ZVHoldridge.attrs ZVHoldridge.dat par_baseline.template 1

# B: límites de partición del experto
& $fid ZVHoldridge_expert_limits.attrs ZVHoldridge.dat par_expert_limits.template 1

# C: mayor ganancia de información
& $fid ZVHoldridge_higher_gain.attrs ZVHoldridge.dat par_higher_gain.template 1

# D: ganancia de 0.3
& $fid ZVHoldridge_gain_03.attrs ZVHoldridge.dat par_gain_03.template 1

# E: poda con CF = 0.2
& $fid ZVHoldridge_pruning.attrs ZVHoldridge.dat par_pruning.template 1

# F: poda con CF = 0.5
& $fid ZVHoldridge_pruning_05.attrs ZVHoldridge.dat par_pruning_05.template 1
```

Las plantillas de validación especifican `testIn ZVHoldridge_validation.dat`
y los nombres de los ficheros de salida mediante `testOut` y `treeOut`.

Una vez obtenidas las salidas, el cuaderno `prepare_data_for_fid.ipynb`
calcula las métricas y las matrices de confusión. La variante F se incluye
en la entrega con su configuración y sus resultados, pero no tiene una
celda de evaluación propia en el cuaderno. Para evaluarla, ejecutar la
siguiente celda después de definir `evaluate_variant()` y
`display_variant_results()`:

```python
metrics_f, results_f, by_zone_f, confusions_f = evaluate_variant(
    "pruning_05", validation_df
)
display_variant_results(metrics_f, results_f, by_zone_f, confusions_f)
```

### 4.5. Prueba final y comparación semántica

Tras seleccionar la configuración C mediante los resultados de validación,
se realiza la prueba final utilizando la plantilla específica, manteniendo
los 528 ejemplos de entrenamiento y reservando los 179 de prueba para
la evaluación:

```powershell
& $fid ZVHoldridge_higher_gain.attrs ZVHoldridge.dat par_higher_gain_test.template 1
```

Las salidas son `higher_gain_test.txt` y `higher_gain_test_tree.txt`.
Si se trabaja con los resultados originales, ambos ficheros ya están incluidos
en `fid_higher_gain_model/`.

Para el análisis de las particiones se utiliza
`ZVHoldridge_higher_gain.attrs.gen`, también incluido en dicha carpeta.
Si es necesario volver a exportar las particiones de la configuración C,
FID dispone de la opción `-p` para ejecutar el preprocesador de partición:

```powershell
& $fid ZVHoldridge_higher_gain.attrs ZVHoldridge.dat par_higher_gain.template 1 -p
```

Ejecutar las celdas finales de `prepare_data_for_fid.ipynb`, que:

1. Leen las funciones de pertenencia aprendidas y las convierten a unidades
   físicas (°C y mm).
2. Extraen las reglas de dos antecedentes del árbol y su clase dominante.
3. Calculan el punto medio del núcleo de cada antecedente.
4. Ejecutan `zonify()` en cada punto representativo y comparan su resultado
   con la clase dominante de la hoja.
5. Identifican las coincidencias y discrepancias semánticas.

Este análisis no sustituye la inferencia de FID: las métricas de validación
y prueba se calculan a partir de las predicciones reales del ejecutable.

## 5. Resultados esperados

Con los datos originales incluidos en la entrega:

| Configuración | Exactitud de validación | Recall macro | F1 macro | Aciertos / 172 | Hojas |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 77,33 % | 68,18 % | 65,58 % | 133 | 89 |
| B | 52,91 % | 45,97 % | 42,39 % | 91 | 54 |
| C | 77,91 % | 71,31 % | 69,40 % | 134 | 81 |
| D | 77,91 % | 71,31 % | 69,40 % | 134 | 81 |
| E | 77,91 % | 71,31 % | 69,40 % | 134 | 81 |
| F | 77,91 % | 71,31 % | 69,40 % | 134 | 81 |

La configuración seleccionada es C. En prueba obtiene 135 aciertos de
179 ejemplos (75,42 % de exactitud), con recall macro del 65,66 % y F1 macro
del 61,99 %. La comparación semántica mediante los núcleos obtiene 69
coincidencias de 80 hojas con dos antecedentes (86,25 %).

## 6. Notas sobre reproducibilidad

- Los resultados de la recopilación y del entrenamiento se conservan en
  los CSV y ficheros de texto originales. La descarga de datos en otra fecha
  puede producir resultados diferentes.
- La discrepancia entre `f1Inf=prod` en las plantillas y la norma T mínima
  indicada por las salidas del ejecutable se explica en el informe. Para
  evaluar el modelo se utilizan las predicciones guardadas de FID.
- El cuaderno de preparación incluye el análisis semántico de los núcleos.
  El análisis complementario de agrupación por hoja de máxima compatibilidad,
  los estudios de casos y las figuras comparativas ABT/APP se presentan en
  el PDF; sus scripts específicos no se incluyen en este ZIP. Los ficheros
  de datos, particiones y árboles necesarios para comprobar esos análisis
  sí se conservan.

El informe contiene también una declaración del uso de inteligencia
artificial generativa en la selección de ubicaciones, el desarrollo del
código y la elaboración y traducción de la documentación.
