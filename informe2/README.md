# Ejecución

Desde esta carpeta (`Master_CRA/informe2`), ejecuta el script principal:

```powershell
python sistemas.py
```

El script procesa los datos de estación y de cuadrícula. Guarda `cuadricula_zonas.csv`, `mapa_zonas.png` y `mapa_margen.png` en el directorio de trabajo.

Para ejecutar el otro script local de comprobación hay que ejecutar de la misma manera que antes:

```powershell
python verificar_biotem.py
```
## Estructura de carpetas y archivos

```text
informe2/
├── DATOS CLIMATICOS/
│   └── (7929)CONOCIMIENTOYRAZONAMIENTOA/
│       ├── A12_Pilar_de_la_Horadada_01_01_2018_01_08_2024.csv
│       ├── AB10_Caudete_01_01_2018_01_08_2024.csv
│       ├── AL07_Hu_rcal-Overa_01_01_2018_01_08_2024.csv
│       ├── BA01_Zalamea_de_la_Serena_01_01_2018_01_08_2024.csv
│       ├── BA05_Jerez_de_los_Caballeros_01_01_2018_01_08_2024.csv
│       ├── BU02_Valle_de_Valdelucio_01_01_2018_01_08_2024.csv
│       ├── CA04_Villamart_n_01_01_2018_01_08_2024.csv
│       ├── CR11_Montiel_01_01_2018_01_08_2024.csv
│       ├── CS03_San_Rafael_del_R_o_01_01_2018_01_08_2024.csv
│       ├── H05_Niebla_01_01_2018_01_08_2024.csv
│       ├── H07_La_Puebla_de_Guzm_n_01_01_2018_01_08_2024.csv
│       ├── H10_Almonte_01_01_2018_01_08_2024.csv
│       ├── HU14_Banast_n_01_01_2018_01_08_2024.csv
│       ├── LE07_Bustillo_del_P_ramo_01_01_2018_01_08_2024.csv
│       ├── LU02_Monforte_de_Lemos_01_01_2018_01_08_2024.csv
│       ├── M01_Center_Finca_experimental_01_01_2018_01_08_2024.csv
│       ├── P01_Torquemada_01_01_2018_01_08_2024.csv
│       ├── V21_Campo_Arc_s_01_01_2018_01_08_2024.csv
│       ├── Z03_Quinto_01_01_2018_01_08_2024.csv
│       └── Z14_Borja_01_01_2018_01_08_2024.csv
├── ESTACIONES/
│   └── LISTA-ESTACIONES.csv
├── IGN/
│   └── (7929)CONOCIMIENTOYRAZONAMIENTOA/
│       └── (7929)CONOCIMIENTOYRAZONAMIENTOA/
│           ├── gadm41_ESP_0.cpg
│           ├── gadm41_ESP_0.dbf
│           ├── gadm41_ESP_0.prj
│           ├── gadm41_ESP_0.shp
│           ├── gadm41_ESP_0.shx
│           ├── gadm41_ESP_1.cpg
│           ├── gadm41_ESP_1.dbf
│           ├── gadm41_ESP_1.prj
│           ├── gadm41_ESP_1.shp
│           ├── gadm41_ESP_1.shx
│           ├── gadm41_ESP_2.cpg
│           ├── gadm41_ESP_2.dbf
│           ├── gadm41_ESP_2.prj
│           ├── gadm41_ESP_2.shp
│           ├── gadm41_ESP_2.shx
│           ├── gadm41_ESP_3.cpg
│           ├── gadm41_ESP_3.dbf
│           ├── gadm41_ESP_3.prj
│           ├── gadm41_ESP_3.shp
│           ├── gadm41_ESP_3.shx
│           ├── gadm41_ESP_4.cpg
│           ├── gadm41_ESP_4.dbf
│           ├── gadm41_ESP_4.prj
│           ├── gadm41_ESP_4.shp
│           ├── gadm41_ESP_4.shx
│           └── PNOA_MDT200_ETRS89_HU30_Espana.tif
├── PUNTOS GEOGRAFICOS/
│   └── DATOS-CUADRICULA.csv
├── cuadricula_zonas.csv
├── datos.py
├── ejemplo_incendio.py
├── mapa_margen.png
├── mapa_zonas.png
├── mapas.py
├── motor_difuso.py
├── niidea.py
├── PaletaZonasVida.csv
├── README.md
└── sistemas.py
└── informe2_cra.pdf
```
