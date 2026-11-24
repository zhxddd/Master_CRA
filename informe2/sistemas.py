"""
VUESTRA ESPECIFICACIÓN: Biotem (dos versiones) y el Zonificador.

Rellenad las partes marcadas con TODO a partir de vuestra especificación
(Sección 1.1 del Informe 2). Cada elemento debe coincidir EXACTAMENTE con
lo que figura en el informe. Mirad ejemplo_incendio.py para ver el formato.
"""
import numpy as np
from motor_difuso import (VariableLinguistica, es, Y, O, NO, inferir_mamdani,
                          inferir_tsk, clasificar, mostrar_traza, procesar_csv)

# ===========================================================================
# BIOTEM
# ===========================================================================
LATITUD = VariableLinguistica("latitud", (0, 90), {
    "tropical": ("trapecio", [0, 0, 11.375, 14.625]),
    "subtropical": ("trapecio", [11.375, 14.625, 25.5125, 29.0875]),
    "templada_calida": ("trapecio", [25.5125, 29.0875, 40.2125, 43.7875]),
    "templada_fria": ("trapecio", [40.2125, 43.7875, 55.40625, 57.19375]),
    "boreal": ("trapecio", [55.40625, 57.19375, 62.978125, 63.921875]),
    "subpolar": ("trapecio", [62.978125, 63.921875, 66.753125, 67.696875]),
    "polar": ("trapecio", [66.753125, 67.696875, 90, 90]),
})

ALTITUD = VariableLinguistica("altitud", (0, 8849), {
    "a_nivel_del_mar": ("trapecio", [0, 0, 875, 1125]),
    "en_torno_a_1000m": ("trapecio", [875, 1125, 1875, 2125]),
    "en_torno_a_2000m": ("trapecio", [1875, 2125, 2875, 3125]),
    "en_torno_a_3000m": ("trapecio", [2875, 3125, 3937.5, 4062.5]),
    "en_torno_a_4000m": ("trapecio", [3937.5, 4062.5, 4468.75, 4531.25]),
    "en_torno_a_4500m": ("trapecio", [4468.75, 4531.25, 4718.75, 4781.25]),
    "4750_mas": ("trapecio", [4718.75, 4781.25, 8849, 8849]),
})

BIOTEMPERATURA = VariableLinguistica("biotemperatura", (0, 30), {
    "fria_extrema": ("trapecio", [0, 0, 1.3125, 1.6875]),
    "muy_fria": ("trapecio", [1.3125, 1.6875, 2.8125, 3.1875]),
    "fria": ("trapecio", [2.8125, 3.1875, 5.625, 6.375]),
    "fresca": ("trapecio", [5.625, 6.375, 11.25, 12.75]),
    "templada": ("trapecio", [11.25, 12.75, 17.25, 18.75]),
    "semicalida": ("trapecio", [17.25, 18.75, 23.25, 24.75]),
    "calida": ("trapecio", [23.25, 24.75, 30, 30]),
    "linea_de_escarcha": ("triangulo", [17.75, 18, 18.25]),
})
VARIABLES_BIOTEM = {"latitud": LATITUD, "altitud": ALTITUD}

# Versión Mamdani, en dos formas: (antecedente, etiqueta de biotemperatura)
# Base canónica: una regla por combinación de etiquetas, siempre con la forma
#   (Y(es("latitud", "..."), es("altitud", "...")), "...")
REGLAS_BIOTEM_CANONICA = [
    (Y(es("latitud", "tropical"), es("altitud", "a_nivel_del_mar")), "calida"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_1000m")), "semicalida"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_2000m")), "templada"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_3000m")), "fresca"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_4000m")), "fria"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_4500m")), "fria_extrema"),
    (Y(es("latitud", "tropical"), es("altitud", "4750_mas")), "fria_extrema"),

    (Y(es("latitud", "subtropical"), es("altitud", "a_nivel_del_mar")), "semicalida"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_1000m")), "templada"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_2000m")), "fresca"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_3000m")), "fria"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_4500m")), "fria_extrema"),
    (Y(es("latitud", "subtropical"), es("altitud", "4750_mas")), "fria_extrema"),

    (Y(es("latitud", "templada_calida"), es("altitud", "a_nivel_del_mar")), "templada"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_1000m")), "fresca"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_2000m")), "fria"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_4500m")), "fria_extrema"),
    (Y(es("latitud", "templada_calida"), es("altitud", "4750_mas")), "fria_extrema"),

    (Y(es("latitud", "templada_fria"), es("altitud", "a_nivel_del_mar")), "fresca"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_1000m")), "fria"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_2000m")), "fria_extrema"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_4500m")), "fria_extrema"),
    (Y(es("latitud", "templada_fria"), es("altitud", "4750_mas")), "fria_extrema"),

    (Y(es("latitud", "boreal"), es("altitud", "a_nivel_del_mar")), "fria"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_1000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_2000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_4500m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "4750_mas")), "fria_extrema"),

    (Y(es("latitud", "subpolar"), es("altitud", "a_nivel_del_mar")), "muy_fria"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_1000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_2000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_4500m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "4750_mas")), "fria_extrema"),

    (Y(es("latitud", "polar"), es("altitud", "a_nivel_del_mar")), "fria_extrema"),
    (Y(es("latitud", "polar"), es("altitud", "en_torno_a_1000m")), "fria_extrema"),
    (Y(es("latitud", "polar"), es("altitud", "en_torno_a_2000m")), "fria_extrema"),
    (Y(es("latitud", "polar"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "polar"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "polar"), es("altitud", "en_torno_a_4500m")), "fria_extrema"),
    (Y(es("latitud", "polar"), es("altitud", "4750_mas")), "fria_extrema"),
]

# Base no canónica: reglas parciales y reglas con O / NO, por ejemplo
#   (es("latitud", "..."), "...")   o   (Y(O(es(...), es(...)), NO(es(...))), "...")
REGLAS_BIOTEM_NO_CANONICA = [
    (es("altitud", "en_torno_a_4500m"), "fria_extrema"),
    (es("altitud", "4750_mas"), "fria_extrema"),
    (es("latitud", "polar"), "fria_extrema"),

    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_2000m")), "fria_extrema"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_1000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_2000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "boreal"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_1000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_2000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_3000m")), "fria_extrema"),
    (Y(es("latitud", "subpolar"), es("altitud", "en_torno_a_4000m")), "fria_extrema"),

    (Y(es("latitud", "tropical"), es("altitud", "a_nivel_del_mar")), "calida"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_1000m")), "semicalida"),
    (Y(es("latitud", "subtropical"), es("altitud", "a_nivel_del_mar")), "semicalida"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_2000m")), "templada"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_1000m")), "templada"),
    (Y(es("latitud", "templada_calida"), es("altitud", "a_nivel_del_mar")), "templada"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_3000m")), "fresca"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_2000m")), "fresca"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_1000m")), "fresca"),
    (Y(es("latitud", "templada_fria"), es("altitud", "a_nivel_del_mar")), "fresca"),
    (Y(es("latitud", "tropical"), es("altitud", "en_torno_a_4000m")), "fria"),
    (Y(es("latitud", "subtropical"), es("altitud", "en_torno_a_3000m")), "fria"),
    (Y(es("latitud", "templada_calida"), es("altitud", "en_torno_a_2000m")), "fria"),
    (Y(es("latitud", "templada_fria"), es("altitud", "en_torno_a_1000m")), "fria"),
    (Y(es("latitud", "boreal"), es("altitud", "a_nivel_del_mar")), "fria"),
    (Y(es("latitud", "subpolar"), es("altitud", "a_nivel_del_mar")), "muy_fria"),
]
VARIABLES_BIOTEM = {"latitud": LATITUD, "altitud": ALTITUD}


TIPO_BIOTEM_V2 = "tsk"
REGLAS_BIOTEM_V2 = [
    (es("latitud", "tropical"), lambda e: 30 - 0.4615 * e["latitud"] - 0.006 * e["altitud"]),
    (es("latitud", "subtropical"), lambda e: 29.379 - 0.4138 * e["latitud"] - 0.006 * e["altitud"]),
    (es("latitud", "templada_calida"), lambda e: 29.379 - 0.4138 * e["latitud"] - 0.006 * e["altitud"]),
    (es("latitud", "templada_fria"), lambda e: 27.273 - 0.3636 * e["latitud"] - 0.006 * e["altitud"]),
    (es("latitud", "boreal"), lambda e: 39.429 - 0.5714 * e["latitud"] - 0.006 * e["altitud"]),
    (es("latitud", "subpolar"), lambda e: 25.5 - 0.3529 * e["latitud"] - 0.006 * e["altitud"]),
    (es("latitud", "polar"), lambda e: 6.136 - 0.0682 * e["latitud"] - 0.006 * e["altitud"]),
]

# Mecanismo de inferencia de la versión Mamdani (basta indicarlo si es el clásico)
TRIPLA, IMPLICACION, DEFUZZIFICADOR = "zadeh", "mamdani", "centroide"   # lo dejamos pero no se usa

def biotem(latitud, altitud, version=1, traza=False):
    """Biotemperatura media anual inferida (°C).
    version: 1 (Mamdani, base canónica), 2 (Mamdani, base no canónica) o 3 (TSK de orden 1)."""
    entradas = {"latitud": abs(latitud), "altitud": altitud}
    if version == 1:
        reglas, tipo = REGLAS_BIOTEM_CANONICA, "mamdani"
    elif version == 2:
        reglas, tipo = REGLAS_BIOTEM_NO_CANONICA, "mamdani"
    elif version == 3:
        reglas, tipo = REGLAS_BIOTEM_V2, TIPO_BIOTEM_V2
    else:
        raise ValueError("version debe ser 1, 2 o 3")
    if tipo == "mamdani":
        valor, t = inferir_mamdani(entradas, VARIABLES_BIOTEM, reglas, BIOTEMPERATURA,
                                   tripla=TRIPLA, implicacion=IMPLICACION, defuzzificador=DEFUZZIFICADOR)
    elif tipo == "tsk":
        valor, t = inferir_tsk(entradas, VARIABLES_BIOTEM, reglas, tripla=TRIPLA)
        valor = max(0.0, valor)   # la biotemperatura no puede ser negativa
    else:
        raise ValueError("Indicad TIPO_BIOTEM_V2: 'mamdani' o 'tsk'")
    if traza:
        mostrar_traza(t)
    return valor

# ===========================================================================
# ZONIFICADOR
# ===========================================================================
ABT = VariableLinguistica("abt", BIOTEMPERATURA.universo, BIOTEMPERATURA.etiquetas)
APP = VariableLinguistica("app", (-1, 7), {
    "extremadamente_baja": ("trapecio", [-1, -1, -0.125, 0.125]),
    "muy_baja": ("trapecio", [-0.125, 0.125, 0.875, 1.125]),
    "baja": ("trapecio", [0.875, 1.125, 1.875, 2.125]),
    "moderada_baja": ("trapecio", [1.875, 2.125, 2.875, 3.125]),
    "moderada": ("trapecio", [2.875, 3.125, 3.875, 4.125]),
    "alta": ("trapecio", [3.875, 4.125, 4.875, 5.125]),
    "muy_alta": ("trapecio", [4.875, 5.125, 5.875, 6.125]),
    "extrema": ("trapecio", [5.875, 6.125, 7, 7]),
}, transformacion=lambda app: np.log2(max(app, 62.5) / 125))
PER = VariableLinguistica("per", (0.125, 32), {
    "superhumedo": ("trapecio", [0.125, 0.125, 0.234375, 0.265625]),
    "perhumedo": ("trapecio", [0.234375, 0.265625, 0.46875, 0.53125]),
    "humedo": ("trapecio", [0.46875, 0.53125, 0.9375, 1.0625]),
    "subhumedo": ("trapecio", [0.9375, 1.0625, 1.875, 2.125]),
    "semiarido": ("trapecio", [1.875, 2.125, 3.75, 4.25]),
    "arido": ("trapecio", [3.75, 4.25, 7.5, 8.5]),
    "perarido": ("trapecio", [7.5, 8.5, 15, 17]),
    "superarido": ("trapecio", [15, 17, 32, 32]),
})
VARIABLES_ZONIFICADOR = {"abt": ABT, "app": APP, "per": PER}

NOMBRES_ZONAS = {
    1: "Desierto polar",
    2: "Tundra seca",
    3: "Tundra húmeda",
    4: "Tundra muy húmeda",
    5: "Tundra pluvial",
    6: "Desierto boreal",
    7: "Matorral boreal seco",
    8: "Bosque boreal húmedo",
    9: "Bosque boreal muy húmedo",
    10: "Bosque boreal pluvial",
    11: "Desierto templado frío",
    12: "Matorral templado frío",
    13: "Estepa templada fría",
    14: "Bosque húmedo templado frío",
    15: "Bosque muy húmedo templado frío",
    16: "Bosque pluvial templado frío",
    17: "Desierto templado cálido",
    18: "Matorral xerófilo templado cálido",
    19: "Matorral espinoso templado cálido",
    20: "Bosque seco templado cálido",
    21: "Bosque húmedo templado cálido",
    22: "Bosque muy húmedo templado cálido",
    23: "Bosque pluvial templado cálido",
    24: "Desierto subtropical",
    25: "Matorral xerófilo subtropical",
    26: "Floresta espinosa subtropical",
    27: "Bosque seco subtropical",
    28: "Selva húmeda subtropical",
    29: "Selva muy húmeda subtropical",
    30: "Selva pluvial subtropical",
    31: "Desierto tropical",
    32: "Matorral xerófilo tropical",
    33: "Floresta espinosa tropical",
    34: "Bosque muy seco tropical",
    35: "Bosque seco tropical",
    36: "Selva húmeda tropical",
    37: "Selva muy húmeda tropical",
    38: "Selva pluvial tropical",
}
# Tabla C1: una regla por combinación de biotemperatura y precipitación.
REGLAS_ZONIFICADOR = [
    (Y(es("abt", "fria_extrema"), es("app", "extremadamente_baja")), 1),
    (Y(es("abt", "fria_extrema"), es("app", "muy_baja")), 1),
    (Y(es("abt", "fria_extrema"), es("app", "baja")), 1),
    (Y(es("abt", "fria_extrema"), es("app", "moderada_baja")), 1),
    (Y(es("abt", "fria_extrema"), es("app", "moderada")), 1),
    (Y(es("abt", "fria_extrema"), es("app", "alta")), 1),
    (Y(es("abt", "fria_extrema"), es("app", "muy_alta")), 1),
    (Y(es("abt", "fria_extrema"), es("app", "extrema")), 1),

    (Y(es("abt", "muy_fria"), es("app", "extremadamente_baja")), 2),
    (Y(es("abt", "muy_fria"), es("app", "muy_baja")), 3),
    (Y(es("abt", "muy_fria"), es("app", "baja")), 4),
    (Y(es("abt", "muy_fria"), es("app", "moderada_baja")), 5),
    (Y(es("abt", "muy_fria"), es("app", "moderada")), 5),
    (Y(es("abt", "muy_fria"), es("app", "alta")), 5),
    (Y(es("abt", "muy_fria"), es("app", "muy_alta")), 5),
    (Y(es("abt", "muy_fria"), es("app", "extrema")), 5),

    (Y(es("abt", "fria"), es("app", "extremadamente_baja")), 6),
    (Y(es("abt", "fria"), es("app", "muy_baja")), 7),
    (Y(es("abt", "fria"), es("app", "baja")), 8),
    (Y(es("abt", "fria"), es("app", "moderada_baja")), 9),
    (Y(es("abt", "fria"), es("app", "moderada")), 10),
    (Y(es("abt", "fria"), es("app", "alta")), 10),
    (Y(es("abt", "fria"), es("app", "muy_alta")), 10),
    (Y(es("abt", "fria"), es("app", "extrema")), 10),

    (Y(es("abt", "fresca"), es("app", "extremadamente_baja")), 11),
    (Y(es("abt", "fresca"), es("app", "muy_baja")), 12),
    (Y(es("abt", "fresca"), es("app", "baja")), 13),
    (Y(es("abt", "fresca"), es("app", "moderada_baja")), 14),
    (Y(es("abt", "fresca"), es("app", "moderada")), 15),
    (Y(es("abt", "fresca"), es("app", "alta")), 16),
    (Y(es("abt", "fresca"), es("app", "muy_alta")), 16),
    (Y(es("abt", "fresca"), es("app", "extrema")), 16),

    (Y(es("abt", "templada"), es("app", "extremadamente_baja")), 17),
    (Y(es("abt", "templada"), es("app", "muy_baja")), 18),
    (Y(es("abt", "templada"), es("app", "baja")), 19),
    (Y(es("abt", "templada"), es("app", "moderada_baja")), 20),
    (Y(es("abt", "templada"), es("app", "moderada")), 21),
    (Y(es("abt", "templada"), es("app", "alta")), 22),
    (Y(es("abt", "templada"), es("app", "muy_alta")), 23),
    (Y(es("abt", "templada"), es("app", "extrema")), 23),

    (Y(es("abt", "semicalida"), es("app", "extremadamente_baja")), 24),
    (Y(es("abt", "semicalida"), es("app", "muy_baja")), 25),
    (Y(es("abt", "semicalida"), es("app", "baja")), 26),
    (Y(es("abt", "semicalida"), es("app", "moderada_baja")), 27),
    (Y(es("abt", "semicalida"), es("app", "moderada")), 28),
    (Y(es("abt", "semicalida"), es("app", "alta")), 29),
    (Y(es("abt", "semicalida"), es("app", "muy_alta")), 30),
    (Y(es("abt", "semicalida"), es("app", "extrema")), 30),

    (Y(es("abt", "calida"), es("app", "extremadamente_baja")), 31),
    (Y(es("abt", "calida"), es("app", "muy_baja")), 32),
    (Y(es("abt", "calida"), es("app", "baja")), 33),
    (Y(es("abt", "calida"), es("app", "moderada_baja")), 34),
    (Y(es("abt", "calida"), es("app", "moderada")), 35),
    (Y(es("abt", "calida"), es("app", "alta")), 36),
    (Y(es("abt", "calida"), es("app", "muy_alta")), 37),
    (Y(es("abt", "calida"), es("app", "extrema")), 38),
]
METODO_DECISION = "maximo"

def zonify(abt, app, traza=False):
    """Zona de vida asignada: código, nombre, grado, margen y grados de las 38 zonas."""
    entradas = {"abt": abt, "app": app, "per": 58.93 * abt / app if app > 0 else 0.0}
    codigo, grado, grados, t = clasificar(entradas, VARIABLES_ZONIFICADOR, REGLAS_ZONIFICADOR,
                                          list(range(1, 39)), tripla=TRIPLA, metodo=METODO_DECISION)
    if traza:
        mostrar_traza(t)
    segundo = sorted(grados.values(), reverse=True)[1]
    resultado = {"zona_codigo": codigo, "zona_nombre": NOMBRES_ZONAS.get(codigo, ""), "zona_grado": grado,
                 "zona_margen": grado - segundo}
    resultado.update({f"grado_{c:02d}": g for c, g in grados.items()})
    return resultado

# ===========================================================================
# Uso por lotes (ejemplos; ajustad nombres de columnas y archivos)
# ===========================================================================
if __name__ == "__main__":
    from pathlib import Path
    # Verificación: comparad con vuestros cálculos a mano
    for v in (1, 2, 3):
        print(v, biotem(42.75, 971, v, traza=True))
    #
    # Estaciones: biotemperatura medida (de los datos mensuales) e inferida
    from datos import leer_estaciones, leer_mensuales, abt_app
    ruta_estaciones = (
    Path(__file__).resolve().parent / "ESTACIONES" / "LISTA-ESTACIONES.csv"
    )   
    est = leer_estaciones(ruta_estaciones)
    print(est)
    ruta = (
        Path(__file__).resolve().parent
        / "DATOS CLIMATICOS"
        / "(7929)CONOCIMIENTOYRAZONAMIENTOA"
        / "BU02_Valle_de_Valdelucio_01_01_2018_01_08_2024.csv"
    )
    abt, app, anios = abt_app(leer_mensuales(ruta))
    print(abt, app, [biotem(42.75, 971, v) for v in (1, 2, 3)], zonify(abt, app))
    #
    # Cuadrícula: Biotem -> Zonificador, por lotes
    import pandas as pd
    from datos import leer_cuadricula
    ruta2 = (
        Path(__file__).resolve().parent
        / "PUNTOS GEOGRAFICOS"
        / "DATOS-CUADRICULA.csv"
    )
    cua = leer_cuadricula(ruta2)
    cua["abt"] = [biotem(la, al, 1) for la, al in zip(cua["latitud"], cua["altitud"])]
    res = pd.concat([cua, pd.DataFrame([zonify(a, p) for a, p in zip(cua["abt"], cua["app"])])], axis=1)
    res.to_csv("cuadricula_zonas.csv", index=False)
    #
    # Mapas (ver mapas.py)
    ruta3 = (
    Path(__file__).resolve().parent
    / "IGN"
    / "(7929)CONOCIMIENTOYRAZONAMIENTOA"
    / "(7929)CONOCIMIENTOYRAZONAMIENTOA"
    / "gadm41_ESP_1.shp"
)
    from mapas import leer_paleta, dibujar_mapa_zonas, dibujar_mapa_margen
    dibujar_mapa_zonas(res, leer_paleta(), ruta_shape=ruta3)
    dibujar_mapa_margen(res, ruta_shape=ruta3)
