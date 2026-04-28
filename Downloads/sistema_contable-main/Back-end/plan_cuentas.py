# ============================================================
# plan_cuentas.py
# Sistema Contable - Plan de Cuentas Completo (PCGE Peru)
# ============================================================

# Diccionario completo del Plan de Cuentas
# Estructura: { codigo: { "nombre": str, "grupo": str, "tipo": str } }

PLAN_CUENTAS = {
    # ── ACTIVO ────────────────────────────────────────────────
    # Activo Corriente
    10: {"nombre": "Efectivo y Equivalentes de Efectivo", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    101: {"nombre": "Caja",                               "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    1011: {"nombre": "Caja",                              "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    104: {"nombre": "Cuentas Corrientes en Instituciones Financieras", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    1041: {"nombre": "Cuentas Corrientes Operativas",     "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    11: {"nombre": "Inversiones al Valor Razonable",      "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    12: {"nombre": "Cuentas por Cobrar Comerciales - Terceros", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    121: {"nombre": "Facturas, Boletas y Otros Comprobantes por Cobrar", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    1211: {"nombre": "No Emitidas",                       "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    1212: {"nombre": "Emitidas en Cartera",               "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    13: {"nombre": "Cuentas por Cobrar Comerciales - Relacionadas", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    14: {"nombre": "Cuentas por Cobrar al Personal, Accionistas y Directores", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    141: {"nombre": "Personal",                           "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    1411: {"nombre": "Préstamos",                         "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    142: {"nombre": "Accionistas o Socios",               "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    1421: {"nombre": "Suscripciones por Cobrar",          "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    16: {"nombre": "Cuentas por Cobrar Diversas - Terceros", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    161: {"nombre": "Préstamos",                          "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    162: {"nombre": "Reclamaciones a Terceros",           "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    163: {"nombre": "Intereses, Regalías y Dividendos",  "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    18: {"nombre": "Servicios y Otros Contratados por Anticipado", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    181: {"nombre": "Costos Financieros",                 "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    182: {"nombre": "Seguros",                            "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    183: {"nombre": "Alquileres",                         "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    19: {"nombre": "Estimación de Cuentas de Cobranza Dudosa", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    20: {"nombre": "Mercaderías",                         "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    201: {"nombre": "Mercaderías Manufacturadas",         "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    2011: {"nombre": "Mercaderías",                       "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    20111: {"nombre": "Costo",                            "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    21: {"nombre": "Productos Terminados",                "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    211: {"nombre": "Productos Manufacturados",           "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    2111: {"nombre": "Productos Terminados",              "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    22: {"nombre": "Subproductos, Desechos y Desperdicios", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    23: {"nombre": "Productos en Proceso",                "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    24: {"nombre": "Materias Primas",                     "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    241: {"nombre": "Materias Primas",                    "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    25: {"nombre": "Materiales Auxiliares, Suministros y Repuestos", "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    251: {"nombre": "Materiales Auxiliares",              "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    252: {"nombre": "Suministros",                        "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},
    253: {"nombre": "Repuestos",                          "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    26: {"nombre": "Envases y Embalajes",                 "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    28: {"nombre": "Existencias por Recibir",             "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    29: {"nombre": "Desvalorización de Existencias",      "grupo": "ACTIVO", "tipo": "ACTIVO CORRIENTE"},

    # Activo No Corriente
    30: {"nombre": "Inversiones Mobiliarias",             "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    31: {"nombre": "Inversiones Inmobiliarias",           "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    32: {"nombre": "Activos Adquiridos en Arrendamiento Financiero", "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    33: {"nombre": "Inmuebles, Maquinaria y Equipo",      "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    331: {"nombre": "Terrenos",                           "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3311: {"nombre": "Terrenos",                          "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    332: {"nombre": "Edificaciones",                      "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3321: {"nombre": "Edificaciones Administrativas",     "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    333: {"nombre": "Maquinaria y Equipo de Explotación", "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3331: {"nombre": "Maquinaria y Equipo de Explotación","grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    334: {"nombre": "Equipo de Transporte",               "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3341: {"nombre": "Vehículos Motorizados",             "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    335: {"nombre": "Muebles y Enseres",                  "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3351: {"nombre": "Muebles",                           "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    336: {"nombre": "Equipos Diversos",                   "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3361: {"nombre": "Equipos de Cómputo y de Telecomunicaciones", "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    337: {"nombre": "Herramientas y Unidades de Reemplazo","grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    338: {"nombre": "Unidades por Recibir",               "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    34: {"nombre": "Intangibles",                         "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    343: {"nombre": "Programas de Cómputo (software)",    "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3431: {"nombre": "Programas de Cómputo",              "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    36: {"nombre": "Desvalorización de Activo Inmovilizado", "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    37: {"nombre": "Activo Diferido",                     "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    371: {"nombre": "Impuesto a la Renta Diferido",       "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3712: {"nombre": "Impuesto a la Renta Diferido - Resultados", "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    38: {"nombre": "Otros Activos",                       "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    39: {"nombre": "Depreciación, Amortización y Agotamiento Acumulados", "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    391: {"nombre": "Depreciación Acumulada",             "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    3913: {"nombre": "Inmuebles, Maquinaria y Equipo - Costo", "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    39132: {"nombre": "Edificaciones",                    "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    39133: {"nombre": "Maquinaria y Equipo de Explotación","grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    39134: {"nombre": "Equipo de Transporte",             "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    39135: {"nombre": "Muebles y Enseres",                "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},
    39136: {"nombre": "Equipos Diversos",                 "grupo": "ACTIVO", "tipo": "ACTIVO NO CORRIENTE"},

    # ── PASIVO ────────────────────────────────────────────────
    # Pasivo Corriente
    40: {"nombre": "Tributos, Contraprestaciones y Aportes al Sistema de Pensiones y de Salud por Pagar", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    401: {"nombre": "Gobierno Central",                   "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4011: {"nombre": "Impuesto General a las Ventas",     "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    40111: {"nombre": "IGV - Cuenta Propia",              "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4017: {"nombre": "Impuesto a la Renta",               "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    40171: {"nombre": "Renta de Tercera Categoría",       "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    403: {"nombre": "Instituciones Públicas",             "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4031: {"nombre": "ESSALUD",                           "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4032: {"nombre": "ONP",                               "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    41: {"nombre": "Remuneraciones y Participaciones por Pagar", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    411: {"nombre": "Remuneraciones por Pagar",           "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4111: {"nombre": "Sueldos y Salarios por Pagar",      "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    413: {"nombre": "Participaciones de los Trabajadores por Pagar", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    415: {"nombre": "Beneficios Sociales de los Trabajadores por Pagar", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4151: {"nombre": "Compensación por Tiempo de Servicios", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4152: {"nombre": "Vacaciones por Pagar",              "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    42: {"nombre": "Cuentas por Pagar Comerciales - Terceros", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    421: {"nombre": "Facturas, Boletas y Otros Comprobantes por Pagar", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4211: {"nombre": "No Emitidas",                       "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4212: {"nombre": "Emitidas",                          "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    423: {"nombre": "Letras por Pagar",                   "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    43: {"nombre": "Cuentas por Pagar Comerciales - Relacionadas", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    44: {"nombre": "Cuentas por Pagar a los Accionistas, Directores y Gerentes", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    441: {"nombre": "Accionistas o Socios",               "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4411: {"nombre": "Dividendos",                        "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    45: {"nombre": "Obligaciones Financieras",            "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    451: {"nombre": "Préstamos de Instituciones Financieras y Otras Entidades", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4511: {"nombre": "Instituciones Financieras",         "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    452: {"nombre": "Contratos de Arrendamiento Financiero", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    4521: {"nombre": "Contratos de Arrendamiento Financiero", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    46: {"nombre": "Cuentas por Pagar Diversas - Terceros", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    461: {"nombre": "Reclamaciones de Terceros",          "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    469: {"nombre": "Otras Cuentas por Pagar Diversas",  "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    47: {"nombre": "Cuentas por Pagar Diversas - Relacionadas", "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    48: {"nombre": "Provisiones",                         "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    481: {"nombre": "Provisión para Litigios",            "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},
    489: {"nombre": "Otras Provisiones",                  "grupo": "PASIVO", "tipo": "PASIVO CORRIENTE"},

    49: {"nombre": "Pasivo Diferido",                     "grupo": "PASIVO", "tipo": "PASIVO NO CORRIENTE"},
    491: {"nombre": "Ingresos Diferidos",                 "grupo": "PASIVO", "tipo": "PASIVO NO CORRIENTE"},
    4911: {"nombre": "Costos Financieros Diferidos",      "grupo": "PASIVO", "tipo": "PASIVO NO CORRIENTE"},

    # ── PATRIMONIO ────────────────────────────────────────────
    50: {"nombre": "Capital",                             "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    501: {"nombre": "Capital Social",                     "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    5011: {"nombre": "Acciones",                          "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},

    52: {"nombre": "Capital Adicional",                   "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    521: {"nombre": "Primas de Emisión",                  "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    522: {"nombre": "Otras Primas",                       "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},

    56: {"nombre": "Resultados No Realizados",            "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},

    57: {"nombre": "Excedente de Revaluación",            "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},

    58: {"nombre": "Reservas",                            "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    581: {"nombre": "Reserva Legal",                      "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    582: {"nombre": "Reserva Facultativa",                "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},

    59: {"nombre": "Resultados Acumulados",               "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    591: {"nombre": "Utilidades No Distribuidas",         "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},
    592: {"nombre": "Pérdidas Acumuladas",                "grupo": "PATRIMONIO", "tipo": "PATRIMONIO"},

    # ── GASTOS ────────────────────────────────────────────────
    60: {"nombre": "Compras",                             "grupo": "GASTOS", "tipo": "GASTO"},
    601: {"nombre": "Mercaderías",                        "grupo": "GASTOS", "tipo": "GASTO"},
    6011: {"nombre": "Mercaderías",                       "grupo": "GASTOS", "tipo": "GASTO"},
    602: {"nombre": "Materias Primas",                    "grupo": "GASTOS", "tipo": "GASTO"},
    6021: {"nombre": "Materias Primas",                   "grupo": "GASTOS", "tipo": "GASTO"},
    603: {"nombre": "Materiales Auxiliares, Suministros y Repuestos", "grupo": "GASTOS", "tipo": "GASTO"},
    6031: {"nombre": "Materiales Auxiliares",             "grupo": "GASTOS", "tipo": "GASTO"},
    6032: {"nombre": "Suministros",                       "grupo": "GASTOS", "tipo": "GASTO"},
    6033: {"nombre": "Repuestos",                         "grupo": "GASTOS", "tipo": "GASTO"},
    604: {"nombre": "Envases y Embalajes",                "grupo": "GASTOS", "tipo": "GASTO"},
    6041: {"nombre": "Envases",                           "grupo": "GASTOS", "tipo": "GASTO"},
    609: {"nombre": "Devoluciones sobre Compras",         "grupo": "GASTOS", "tipo": "GASTO"},
    6091: {"nombre": "Mercaderías",                       "grupo": "GASTOS", "tipo": "GASTO"},
    6092: {"nombre": "Materias Primas",                   "grupo": "GASTOS", "tipo": "GASTO"},

    61: {"nombre": "Variación de Existencias",            "grupo": "GASTOS", "tipo": "GASTO"},
    611: {"nombre": "Mercaderías",                        "grupo": "GASTOS", "tipo": "GASTO"},
    612: {"nombre": "Materias Primas",                    "grupo": "GASTOS", "tipo": "GASTO"},
    613: {"nombre": "Materiales Auxiliares, Suministros y Repuestos", "grupo": "GASTOS", "tipo": "GASTO"},
    614: {"nombre": "Envases y Embalajes",                "grupo": "GASTOS", "tipo": "GASTO"},
    615: {"nombre": "Existencias de Servicios Terminados","grupo": "GASTOS", "tipo": "GASTO"},
    619: {"nombre": "Otras Existencias",                  "grupo": "GASTOS", "tipo": "GASTO"},

    62: {"nombre": "Gastos de Personal, Directores y Gerentes", "grupo": "GASTOS", "tipo": "GASTO"},
    621: {"nombre": "Remuneraciones",                     "grupo": "GASTOS", "tipo": "GASTO"},
    6211: {"nombre": "Sueldos y Salarios",                "grupo": "GASTOS", "tipo": "GASTO"},
    6212: {"nombre": "Comisiones",                        "grupo": "GASTOS", "tipo": "GASTO"},
    622: {"nombre": "Otras Remuneraciones",               "grupo": "GASTOS", "tipo": "GASTO"},
    6221: {"nombre": "Retribución al Directorio",         "grupo": "GASTOS", "tipo": "GASTO"},
    623: {"nombre": "Indemnizaciones",                    "grupo": "GASTOS", "tipo": "GASTO"},
    6231: {"nombre": "Indemnizaciones",                   "grupo": "GASTOS", "tipo": "GASTO"},
    624: {"nombre": "Capacitación",                       "grupo": "GASTOS", "tipo": "GASTO"},
    6241: {"nombre": "Capacitación",                      "grupo": "GASTOS", "tipo": "GASTO"},
    625: {"nombre": "Atención al Personal",               "grupo": "GASTOS", "tipo": "GASTO"},
    6251: {"nombre": "Atención al Personal",              "grupo": "GASTOS", "tipo": "GASTO"},
    626: {"nombre": "Seguridad y Previsión Social",       "grupo": "GASTOS", "tipo": "GASTO"},
    6261: {"nombre": "Seguridad Social",                  "grupo": "GASTOS", "tipo": "GASTO"},
    6271: {"nombre": "Régimen de Prestaciones de Salud",  "grupo": "GASTOS", "tipo": "GASTO"},
    627: {"nombre": "Seguridad y Previsión Social",       "grupo": "GASTOS", "tipo": "GASTO"},
    6271: {"nombre": "Régimen de Prestaciones de Salud",  "grupo": "GASTOS", "tipo": "GASTO"},
    628: {"nombre": "Retribuciones al Directorio",        "grupo": "GASTOS", "tipo": "GASTO"},
    629: {"nombre": "Beneficios Sociales de los Trabajadores", "grupo": "GASTOS", "tipo": "GASTO"},
    6291: {"nombre": "Compensación por Tiempo de Servicios", "grupo": "GASTOS", "tipo": "GASTO"},
    6292: {"nombre": "Vacaciones",                        "grupo": "GASTOS", "tipo": "GASTO"},

    63: {"nombre": "Gastos de Servicios Prestados por Terceros", "grupo": "GASTOS", "tipo": "GASTO"},
    631: {"nombre": "Transporte, Correos y Gastos de Viaje", "grupo": "GASTOS", "tipo": "GASTO"},
    6311: {"nombre": "Transporte",                        "grupo": "GASTOS", "tipo": "GASTO"},
    6312: {"nombre": "Correos y Telecomunicaciones",      "grupo": "GASTOS", "tipo": "GASTO"},
    6313: {"nombre": "Gastos de Viaje",                   "grupo": "GASTOS", "tipo": "GASTO"},
    632: {"nombre": "Asesoría y Consultoría",             "grupo": "GASTOS", "tipo": "GASTO"},
    6321: {"nombre": "Auditoría",                         "grupo": "GASTOS", "tipo": "GASTO"},
    6322: {"nombre": "Consultoría",                       "grupo": "GASTOS", "tipo": "GASTO"},
    6323: {"nombre": "Asesoría Legal",                    "grupo": "GASTOS", "tipo": "GASTO"},
    633: {"nombre": "Producción Encargada a Terceros",    "grupo": "GASTOS", "tipo": "GASTO"},
    634: {"nombre": "Mantenimiento y Reparaciones",       "grupo": "GASTOS", "tipo": "GASTO"},
    6341: {"nombre": "Edificios y Estructuras",           "grupo": "GASTOS", "tipo": "GASTO"},
    6342: {"nombre": "Instalaciones",                     "grupo": "GASTOS", "tipo": "GASTO"},
    6343: {"nombre": "Maquinaria y Equipos",              "grupo": "GASTOS", "tipo": "GASTO"},
    635: {"nombre": "Alquileres",                         "grupo": "GASTOS", "tipo": "GASTO"},
    6351: {"nombre": "Edificios",                         "grupo": "GASTOS", "tipo": "GASTO"},
    6352: {"nombre": "Equipos",                           "grupo": "GASTOS", "tipo": "GASTO"},
    636: {"nombre": "Servicios Básicos",                  "grupo": "GASTOS", "tipo": "GASTO"},
    6361: {"nombre": "Energía Eléctrica",                 "grupo": "GASTOS", "tipo": "GASTO"},
    6362: {"nombre": "Gas",                               "grupo": "GASTOS", "tipo": "GASTO"},
    6363: {"nombre": "Agua",                              "grupo": "GASTOS", "tipo": "GASTO"},
    637: {"nombre": "Publicidad, Publicaciones, Relaciones Públicas", "grupo": "GASTOS", "tipo": "GASTO"},
    6371: {"nombre": "Publicidad",                        "grupo": "GASTOS", "tipo": "GASTO"},
    638: {"nombre": "Servicios de Seguridad y Vigilancia","grupo": "GASTOS", "tipo": "GASTO"},
    6381: {"nombre": "Vigilancia",                        "grupo": "GASTOS", "tipo": "GASTO"},
    639: {"nombre": "Otros Servicios Prestados por Terceros", "grupo": "GASTOS", "tipo": "GASTO"},
    6391: {"nombre": "Otros Servicios Prestados por Terceros", "grupo": "GASTOS", "tipo": "GASTO"},

    64: {"nombre": "Gastos por Tributos",                 "grupo": "GASTOS", "tipo": "GASTO"},
    641: {"nombre": "Gobierno Central",                   "grupo": "GASTOS", "tipo": "GASTO"},
    6411: {"nombre": "Impuesto a la Renta",               "grupo": "GASTOS", "tipo": "GASTO"},
    6412: {"nombre": "Impuesto General a las Ventas",     "grupo": "GASTOS", "tipo": "GASTO"},
    642: {"nombre": "Gobierno Local",                     "grupo": "GASTOS", "tipo": "GASTO"},
    6421: {"nombre": "Impuesto Predial",                  "grupo": "GASTOS", "tipo": "GASTO"},

    65: {"nombre": "Otros Gastos de Gestión",             "grupo": "GASTOS", "tipo": "GASTO"},
    651: {"nombre": "Seguros",                            "grupo": "GASTOS", "tipo": "GASTO"},
    6511: {"nombre": "Seguros",                           "grupo": "GASTOS", "tipo": "GASTO"},
    652: {"nombre": "Regalías",                           "grupo": "GASTOS", "tipo": "GASTO"},
    653: {"nombre": "Suscripciones y Cotizaciones",       "grupo": "GASTOS", "tipo": "GASTO"},
    655: {"nombre": "Costo Neto de Enajenación de Activos","grupo": "GASTOS", "tipo": "GASTO"},
    6551: {"nombre": "Inversiones Mobiliarias",           "grupo": "GASTOS", "tipo": "GASTO"},
    656: {"nombre": "Suministros",                        "grupo": "GASTOS", "tipo": "GASTO"},
    6561: {"nombre": "Suministros de Oficina",            "grupo": "GASTOS", "tipo": "GASTO"},
    659: {"nombre": "Otros Gastos de Gestión",            "grupo": "GASTOS", "tipo": "GASTO"},
    6591: {"nombre": "Donaciones",                        "grupo": "GASTOS", "tipo": "GASTO"},
    6592: {"nombre": "Sanciones Administrativas",         "grupo": "GASTOS", "tipo": "GASTO"},

    66: {"nombre": "Pérdida por Medición de Activos No Financieros al VR", "grupo": "GASTOS", "tipo": "GASTO"},

    67: {"nombre": "Gastos Financieros",                  "grupo": "GASTOS", "tipo": "GASTO"},
    671: {"nombre": "Gastos en Operaciones con Terceros", "grupo": "GASTOS", "tipo": "GASTO"},
    6711: {"nombre": "Intereses",                         "grupo": "GASTOS", "tipo": "GASTO"},
    672: {"nombre": "Gastos en Operaciones con Relacionadas", "grupo": "GASTOS", "tipo": "GASTO"},
    673: {"nombre": "Intereses por Préstamos y Otras Obligaciones", "grupo": "GASTOS", "tipo": "GASTO"},
    6731: {"nombre": "Obligaciones con Instituciones Financieras", "grupo": "GASTOS", "tipo": "GASTO"},
    676: {"nombre": "Diferencia de Cambio",               "grupo": "GASTOS", "tipo": "GASTO"},

    68: {"nombre": "Valuación y Deterioro de Activos y Provisiones", "grupo": "GASTOS", "tipo": "GASTO"},
    681: {"nombre": "Depreciación",                       "grupo": "GASTOS", "tipo": "GASTO"},
    6814: {"nombre": "Depreciación de Inmuebles, Maquinaria y Equipo - Costo", "grupo": "GASTOS", "tipo": "GASTO"},
    68141: {"nombre": "Edificaciones",                    "grupo": "GASTOS", "tipo": "GASTO"},
    68142: {"nombre": "Maquinaria y Equipo de Explotación","grupo": "GASTOS", "tipo": "GASTO"},
    68143: {"nombre": "Equipo de Transporte",             "grupo": "GASTOS", "tipo": "GASTO"},
    68144: {"nombre": "Muebles y Enseres",                "grupo": "GASTOS", "tipo": "GASTO"},
    68145: {"nombre": "Equipos Diversos",                 "grupo": "GASTOS", "tipo": "GASTO"},
    682: {"nombre": "Amortización de Intangibles",        "grupo": "GASTOS", "tipo": "GASTO"},
    6821: {"nombre": "De Activos Intangibles",            "grupo": "GASTOS", "tipo": "GASTO"},
    684: {"nombre": "Valuación de Activos",               "grupo": "GASTOS", "tipo": "GASTO"},
    685: {"nombre": "Deterioro del Valor de los Activos", "grupo": "GASTOS", "tipo": "GASTO"},
    686: {"nombre": "Provisiones",                        "grupo": "GASTOS", "tipo": "GASTO"},
    6861: {"nombre": "Provisión para Litigios",           "grupo": "GASTOS", "tipo": "GASTO"},
    6862: {"nombre": "Provisión por Desmantelamiento",    "grupo": "GASTOS", "tipo": "GASTO"},

    69: {"nombre": "Costo de Ventas",                     "grupo": "GASTOS", "tipo": "GASTO"},
    691: {"nombre": "Mercaderías",                        "grupo": "GASTOS", "tipo": "GASTO"},
    6911: {"nombre": "Mercaderías",                       "grupo": "GASTOS", "tipo": "GASTO"},
    69111: {"nombre": "Costo",                            "grupo": "GASTOS", "tipo": "GASTO"},
    692: {"nombre": "Productos Terminados",               "grupo": "GASTOS", "tipo": "GASTO"},
    6921: {"nombre": "Productos Manufacturados",          "grupo": "GASTOS", "tipo": "GASTO"},
    693: {"nombre": "Subproductos, Desechos y Desperdicios", "grupo": "GASTOS", "tipo": "GASTO"},
    695: {"nombre": "Gastos de Operación",                "grupo": "GASTOS", "tipo": "GASTO"},

    # ── INGRESOS ──────────────────────────────────────────────
    70: {"nombre": "Ventas",                              "grupo": "INGRESOS", "tipo": "INGRESO"},
    701: {"nombre": "Mercaderías",                        "grupo": "INGRESOS", "tipo": "INGRESO"},
    7011: {"nombre": "Mercaderías",                       "grupo": "INGRESOS", "tipo": "INGRESO"},
    70111: {"nombre": "Terceros",                         "grupo": "INGRESOS", "tipo": "INGRESO"},
    702: {"nombre": "Productos Terminados",               "grupo": "INGRESOS", "tipo": "INGRESO"},
    7021: {"nombre": "Productos Manufacturados",          "grupo": "INGRESOS", "tipo": "INGRESO"},
    703: {"nombre": "Subproductos, Desechos y Desperdicios", "grupo": "INGRESOS", "tipo": "INGRESO"},
    704: {"nombre": "Prestación de Servicios",            "grupo": "INGRESOS", "tipo": "INGRESO"},
    7041: {"nombre": "Terceros",                          "grupo": "INGRESOS", "tipo": "INGRESO"},
    709: {"nombre": "Devoluciones sobre Ventas",          "grupo": "INGRESOS", "tipo": "INGRESO"},
    7091: {"nombre": "Mercaderías",                       "grupo": "INGRESOS", "tipo": "INGRESO"},
    7092: {"nombre": "Productos Terminados",              "grupo": "INGRESOS", "tipo": "INGRESO"},

    71: {"nombre": "Variación de la Producción Almacenada", "grupo": "INGRESOS", "tipo": "INGRESO"},
    711: {"nombre": "Productos Terminados",               "grupo": "INGRESOS", "tipo": "INGRESO"},
    712: {"nombre": "Subproductos, Desechos y Desperdicios", "grupo": "INGRESOS", "tipo": "INGRESO"},
    713: {"nombre": "Productos en Proceso",               "grupo": "INGRESOS", "tipo": "INGRESO"},

    72: {"nombre": "Producción de Activo Inmovilizado",   "grupo": "INGRESOS", "tipo": "INGRESO"},
    721: {"nombre": "Inversiones Inmobiliarias",          "grupo": "INGRESOS", "tipo": "INGRESO"},
    722: {"nombre": "Inmuebles, Maquinaria y Equipo",     "grupo": "INGRESOS", "tipo": "INGRESO"},

    73: {"nombre": "Descuentos, Rebajas y Bonificaciones Obtenidos", "grupo": "INGRESOS", "tipo": "INGRESO"},
    731: {"nombre": "Descuentos, Rebajas y Bonificaciones Obtenidos", "grupo": "INGRESOS", "tipo": "INGRESO"},

    74: {"nombre": "Descuentos, Rebajas y Bonificaciones Concedidos", "grupo": "INGRESOS", "tipo": "INGRESO"},

    75: {"nombre": "Otros Ingresos de Gestión",           "grupo": "INGRESOS", "tipo": "INGRESO"},
    751: {"nombre": "Regalías",                           "grupo": "INGRESOS", "tipo": "INGRESO"},
    752: {"nombre": "Alquileres",                         "grupo": "INGRESOS", "tipo": "INGRESO"},
    753: {"nombre": "Servicios en Beneficio del Personal","grupo": "INGRESOS", "tipo": "INGRESO"},
    754: {"nombre": "Subsidios Gubernamentales",          "grupo": "INGRESOS", "tipo": "INGRESO"},
    755: {"nombre": "Recuperación de Cuentas de Valuación","grupo": "INGRESOS", "tipo": "INGRESO"},
    756: {"nombre": "Enajenación de Activos",             "grupo": "INGRESOS", "tipo": "INGRESO"},
    7561: {"nombre": "Inversiones Mobiliarias",           "grupo": "INGRESOS", "tipo": "INGRESO"},
    759: {"nombre": "Otros Ingresos de Gestión",          "grupo": "INGRESOS", "tipo": "INGRESO"},

    76: {"nombre": "Ganancia por Medición de Activos No Financieros al VR", "grupo": "INGRESOS", "tipo": "INGRESO"},

    77: {"nombre": "Ingresos Financieros",                "grupo": "INGRESOS", "tipo": "INGRESO"},
    771: {"nombre": "Ganancia por Instrumentos Financieros", "grupo": "INGRESOS", "tipo": "INGRESO"},
    772: {"nombre": "Rendimientos Ganados",               "grupo": "INGRESOS", "tipo": "INGRESO"},
    7721: {"nombre": "Depósitos en Instituciones Financieras", "grupo": "INGRESOS", "tipo": "INGRESO"},
    773: {"nombre": "Dividendos",                         "grupo": "INGRESOS", "tipo": "INGRESO"},
    775: {"nombre": "Descuento en Compras",               "grupo": "INGRESOS", "tipo": "INGRESO"},
    776: {"nombre": "Diferencia de Cambio",               "grupo": "INGRESOS", "tipo": "INGRESO"},
    779: {"nombre": "Otros Ingresos Financieros",         "grupo": "INGRESOS", "tipo": "INGRESO"},

    78: {"nombre": "Cargas Cubiertas por Provisiones",    "grupo": "INGRESOS", "tipo": "INGRESO"},
    781: {"nombre": "Cargas Cubiertas por Provisiones",   "grupo": "INGRESOS", "tipo": "INGRESO"},

    79: {"nombre": "Cargas Imputables a Cuentas de Costos y Gastos", "grupo": "INGRESOS", "tipo": "INGRESO"},
    791: {"nombre": "Cargas Imputables a Cuentas de Costos y Gastos", "grupo": "INGRESOS", "tipo": "INGRESO"},

    # ── CUENTAS DE ORDEN ──────────────────────────────────────
    80: {"nombre": "Cuentas de Orden Deudoras",           "grupo": "ORDEN", "tipo": "ORDEN"},
    89: {"nombre": "Cuentas de Orden Acreedoras",         "grupo": "ORDEN", "tipo": "ORDEN"},

    # ── GASTOS POR NATURALEZA (Función) ───────────────────────
    90: {"nombre": "Costo de Producción",                 "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    91: {"nombre": "Gastos de Administración",            "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    92: {"nombre": "Gastos de Ventas",                    "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    93: {"nombre": "Costo de Servicios",                  "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    94: {"nombre": "Gastos Administrativos",              "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    95: {"nombre": "Gastos de Ventas y Distribución",     "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    96: {"nombre": "Gastos Financieros por Función",      "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    97: {"nombre": "Gastos Financieros",                  "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    98: {"nombre": "Participación en los Resultados",     "grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
    99: {"nombre": "Ganancia (Pérdida) Neta del Ejercicio","grupo": "GASTOS POR FUNCION", "tipo": "GASTO POR FUNCION"},
}


# Alias comunes que los enunciados pueden mencionar
ALIAS_CUENTAS = {
    # Caja / Efectivo
    "caja": 101,
    "efectivo": 101,
    "efectivo y equivalentes": 10,
    "banco": 104,
    "bancos": 104,
    "cuenta bancaria": 104,
    "cuenta corriente": 104,
    # Cuentas por cobrar
    "cuentas por cobrar": 12,
    "clientes": 121,
    "facturas por cobrar": 121,
    # Inventarios / Existencias
    "mercaderías": 20,
    "mercancias": 20,
    "mercaderia": 20,
    "inventario": 20,
    "existencias": 20,
    "productos terminados": 21,
    "materias primas": 24,
    "suministros": 252,
    # Activos fijos
    "terrenos": 331,
    "edificios": 332,
    "edificaciones": 332,
    "maquinaria": 333,
    "maquinaria y equipo": 333,
    "equipos": 336,
    "muebles": 335,
    "muebles y enseres": 335,
    "vehiculos": 334,
    "vehículos": 334,
    "intangibles": 34,
    "software": 343,
    "depreciacion acumulada": 391,
    "depreciación acumulada": 391,
    # Pasivos
    "cuentas por pagar": 42,
    "proveedores": 421,
    "tributos por pagar": 40,
    "igv por pagar": 4011,
    "igv": 4011,
    "impuesto a la renta": 4017,
    "impuesto renta": 4017,
    "remuneraciones por pagar": 411,
    "sueldos por pagar": 411,
    "obligaciones financieras": 45,
    "prestamo bancario": 451,
    "préstamo bancario": 451,
    "prestamos bancarios": 451,
    # Patrimonio
    "capital": 50,
    "capital social": 501,
    "resultados acumulados": 59,
    "utilidades retenidas": 591,
    "perdidas acumuladas": 592,
    "reserva legal": 581,
    # Gastos
    "compras": 60,
    "costo de ventas": 69,
    "gastos de personal": 62,
    "sueldos": 6211,
    "salarios": 6211,
    "gastos de administracion": 91,
    "gastos administrativos": 91,
    "gastos de ventas": 92,
    "depreciacion": 681,
    "depreciación": 681,
    "seguros": 651,
    "alquileres": 635,
    "servicios basicos": 636,
    "agua": 6363,
    "luz": 6361,
    "energia electrica": 6361,
    "telefono": 6312,
    "internet": 6312,
    "publicidad": 6371,
    "gastos financieros": 67,
    "intereses": 6711,
    # Ingresos
    "ventas": 70,
    "ingresos por ventas": 70,
    "servicios": 704,
    "ingresos financieros": 77,
    "otros ingresos": 759,
    # Variacion existencias
    "variacion de existencias": 61,
    "variacion de mercaderias": 611,
    # Costo
    "costo de produccion": 90,
}


def buscar_cuenta_por_nombre(texto: str) -> list:
    """
    Busca cuentas cuyo nombre contenga el texto dado (sin importar mayúsculas).
    Retorna lista de (codigo, info).
    """
    texto = texto.lower().strip()
    resultados = []
    for cod, info in PLAN_CUENTAS.items():
        if texto in info["nombre"].lower():
            resultados.append((cod, info))
    return resultados


def obtener_info_cuenta(codigo: int) -> dict | None:
    """Retorna información de una cuenta por su código, o None si no existe."""
    return PLAN_CUENTAS.get(codigo)


def obtener_codigo_por_alias(alias: str) -> int | None:
    """Retorna el código de cuenta a partir de un alias común."""
    return ALIAS_CUENTAS.get(alias.lower().strip())
