# ============================================================
# motor_contable.py
# Recibe los asientos interpretados por Gemini y los registra
# en la base de datos usando las funciones de conexion_bd.py
# ============================================================

from conexion_bd import (
    insertar_cuenta,
    obtener_cuenta,
    insertar_asiento,
    insertar_partida,
    insertar_transaccion,
    generar_balance_comprobacion,
    obtener_mayor_completo,
    obtener_cuentas_por_grupo
)
from datetime import datetime


# ------------------------------------------------------------
# PLAN DE CUENTAS BASE
# ------------------------------------------------------------

PLAN_CUENTAS = {
    10: ("Caja (Efectivo)",                        "ACTIVO",  "CAJA"),
    12: ("Cuentas x Cobrar Comercial",             "ACTIVO",  "CUENTAS X COBRAR COMERCIAL"),
    20: ("Inventarios",                             "ACTIVO",  "INVENTARIOS"),
    33: ("Activo Fijo",                             "ACTIVO",  "ACTIVO FIJO"),
    39: ("Depreciación Acumulada",                  "ACTIVO",  "DEPRECIACION ACUMULADA"),
    41: ("Remuneraciones por Pagar",                "PASIVO",  "REMUNERACIONES POR PAGAR"),
    42: ("Cuentas x Pagar Comercial",              "PASIVO",  "CUENTAS X PAGAR COMERCIAL"),
    50: ("Patrimonio (Capital Social)",             "CAPITAL", "PATRIMONIO"),
    70: ("Ingresos (Ventas)",                       "CAPITAL", "INGRESO (VENTAS)"),
    75: ("Otros Ingresos",                          "CAPITAL", "OTROS INGRESOS"),
    62: ("Gastos de Personal",                      "CAPITAL", "GASTO DE PERSONAL"),
    63: ("Gastos de Servicios Prestados",           "CAPITAL", "GASTO DE SERVICIOS PRESTADOS POR TERCEROS"),
    66: ("Pérdidas de Activo",                      "CAPITAL", "PERDIDAS DE ACTIVO"),
    68: ("Gastos de Depreciación",                  "CAPITAL", "GASTOS DE DEPRECIACION"),
    69: ("Costo de Ventas",                         "CAPITAL", "COSTO DE VENTAS"),
}


# ------------------------------------------------------------
# FUNCIONES AUXILIARES
# ------------------------------------------------------------

def asegurar_cuenta(cod_cuenta: int):
    """
    Verifica si una cuenta existe en la BD.
    Si no existe, la crea automáticamente usando el plan de cuentas base.
    """
    cuenta = obtener_cuenta(cod_cuenta)
    if cuenta:
        return

    if cod_cuenta in PLAN_CUENTAS:
        nombre, grupo, tipo = PLAN_CUENTAS[cod_cuenta]
    else:
        nombre = f"Cuenta {cod_cuenta}"
        grupo  = "CAPITAL"
        tipo   = "GENERICA"
        print(f"[ADVERTENCIA] Cuenta {cod_cuenta} no está en el plan base. "
              f"Se registra como genérica.")

    insertar_cuenta(cod_cuenta, nombre, grupo, tipo)


def parsear_fecha(fecha_str: str):
    """
    Convierte el string de fecha que devuelve Gemini a objeto date.
    Soporta formatos: DD/MM/AAAA y DD/MM/AA
    """
    formatos = ["%d/%m/%Y", "%d/%m/%y"]
    for fmt in formatos:
        try:
            return datetime.strptime(fecha_str, fmt).date()
        except ValueError:
            continue
    raise ValueError(
        f"Formato de fecha no reconocido: '{fecha_str}'. "
        f"Se esperaba DD/MM/AAAA."
    )


# ------------------------------------------------------------
# FUNCIÓN PRINCIPAL — registrar asientos
# ------------------------------------------------------------

def procesar_asientos(asientos: list) -> dict:
    """
    Recibe la lista de asientos interpretados por Gemini
    y los registra completos en la base de datos.
    """
    resumen = {
        "total"       : len(asientos),
        "exitosos"    : 0,
        "fallidos"    : 0,
        "errores"     : [],
        "ids_asientos": []
    }

    print(f"\n{'='*55}")
    print(f"  MOTOR CONTABLE — Procesando {len(asientos)} asiento(s)")
    print(f"{'='*55}")

    for i, asiento in enumerate(asientos, start=1):
        print(f"\n[{i}/{len(asientos)}] Procesando: {asiento.get('glosa', 'Sin descripción')}")

        try:
            fecha         = parsear_fecha(asiento['fecha'])
            partidas      = asiento['partidas']
            total_debe    = sum(p['monto'] for p in partidas if p['tipo_movimiento'] == 'D')
            total_haber   = sum(p['monto'] for p in partidas if p['tipo_movimiento'] == 'H')
            total_cuentas = len(partidas)

            for partida in partidas:
                asegurar_cuenta(partida['cod_cuenta'])

            cod_asiento = insertar_asiento(
                fecha         = fecha,
                glosa         = asiento.get('glosa', ''),
                total_cuentas = total_cuentas,
                saldo_debe    = total_debe,
                saldo_haber   = total_haber
            )

            if not cod_asiento:
                raise RuntimeError("No se pudo insertar el asiento en la BD.")

            for partida in partidas:
                exito = insertar_partida(
                    cod_asiento     = cod_asiento,
                    cod_cuenta      = partida['cod_cuenta'],
                    tipo_movimiento = partida['tipo_movimiento'],
                    monto           = partida['monto']
                )
                if not exito:
                    raise RuntimeError(
                        f"Error al insertar partida cuenta {partida['cod_cuenta']}."
                    )

            insertar_transaccion(
                cod_asiento     = cod_asiento,
                tipo            = asiento.get('tipo_transaccion', 'OTRO'),
                subtipo         = asiento.get('sub_tipo_transaccion', 'OTRO'),
                fecha           = fecha,
                monto           = total_debe,
                cod_metodo_pago = asiento.get('metodo_pago', 1)
            )

            resumen["exitosos"]    += 1
            resumen["ids_asientos"].append(cod_asiento)
            print(f"  → Asiento #{cod_asiento} registrado correctamente.")

        except Exception as e:
            resumen["fallidos"] += 1
            resumen["errores"].append({
                "asiento": asiento.get('glosa', f'Asiento #{i}'),
                "error"  : str(e)
            })
            print(f"  [ERROR] No se pudo procesar este asiento: {e}")
            continue

    print(f"\n{'='*55}")
    print(f"  RESUMEN DEL PROCESAMIENTO")
    print(f"{'='*55}")
    print(f"  Total procesados : {resumen['total']}")
    print(f"  Exitosos         : {resumen['exitosos']}")
    print(f"  Fallidos         : {resumen['fallidos']}")

    if resumen["errores"]:
        print(f"\n  Errores detallados:")
        for err in resumen["errores"]:
            print(f"  - {err['asiento']}: {err['error']}")

    print(f"{'='*55}\n")
    return resumen


def generar_reportes(mes: int, anio: int) -> dict:
    """
    Genera el balance de comprobación y retorna el mayor completo.
    """
    print(f"\n[INFO] Generando reportes para {mes}/{anio}...")

    cod_balance = generar_balance_comprobacion(mes, anio)
    mayor       = obtener_mayor_completo()

    movimientos = []
    for fila in mayor:
        movimientos.append({
            "cod_cuenta": fila[0],
            "nombre"    : fila[1],
            "fecha"     : str(fila[2]),
            "glosa"     : fila[3],
            "debe"      : float(fila[4]),
            "haber"     : float(fila[5])
        })

    return {
        "cod_balance": cod_balance,
        "mayor"      : movimientos
    }


# ------------------------------------------------------------
# ESTADO DE SITUACIÓN FINANCIERA
# ------------------------------------------------------------

def generar_esf() -> dict:
    """
    Genera el Estado de Situación Financiera (Balance General).
    Clasifica las cuentas en Activo, Pasivo y Patrimonio.
    Verifica que: Total Activo = Total Pasivo + Patrimonio.
    """
    print("[INFO] Generando Estado de Situación Financiera...")

    cuentas_activo  = obtener_cuentas_por_grupo('ACTIVO')
    cuentas_pasivo  = obtener_cuentas_por_grupo('PASIVO')
    cuentas_capital = obtener_cuentas_por_grupo('CAPITAL')

    def formatear_cuentas(filas):
        resultado = []
        for f in filas:
            resultado.append({
                "cod_cuenta"   : f[0],
                "nombre_cuenta": f[1],
                "tipo_cuenta"  : f[2],
                "saldo_debe"   : float(f[3]),
                "saldo_haber"  : float(f[4]),
                "saldo_neto"   : float(f[5])
            })
        return resultado

    activos    = formatear_cuentas(cuentas_activo)
    pasivos    = formatear_cuentas(cuentas_pasivo)
    patrimonio = formatear_cuentas(
        [f for f in cuentas_capital if f[0] == 50]
    )

    total_activo            = sum(c["saldo_neto"] for c in activos)
    total_pasivo            = sum(c["saldo_neto"] for c in pasivos)
    total_patrimonio        = sum(c["saldo_neto"] for c in patrimonio)
    total_pasivo_patrimonio = total_pasivo + total_patrimonio
    cuadrado = round(total_activo, 2) == round(total_pasivo_patrimonio, 2)

    if cuadrado:
        print(f"[OK] ESF cuadrado → Activo: S/ {total_activo:.2f} = "
              f"Pasivo + Patrimonio: S/ {total_pasivo_patrimonio:.2f}")
    else:
        print(f"[ADVERTENCIA] ESF descuadrado → "
              f"Activo: S/ {total_activo:.2f} | "
              f"Pasivo + Patrimonio: S/ {total_pasivo_patrimonio:.2f}")

    return {
        "activo": {
            "cuentas": activos,
            "total"  : round(total_activo, 2)
        },
        "pasivo": {
            "cuentas": pasivos,
            "total"  : round(total_pasivo, 2)
        },
        "patrimonio": {
            "cuentas": patrimonio,
            "total"  : round(total_patrimonio, 2)
        },
        "total_pasivo_patrimonio": round(total_pasivo_patrimonio, 2),
        "cuadrado": cuadrado
    }


# ------------------------------------------------------------
# ESTADO DE RESULTADOS
# ------------------------------------------------------------

def generar_er() -> dict:
    """
    Genera el Estado de Resultados (Ganancias y Pérdidas).
    Calcula: Utilidad Bruta → Utilidad Operativa → UAI.
    """
    print("[INFO] Generando Estado de Resultados...")

    cuentas_capital = obtener_cuentas_por_grupo('CAPITAL')

    INGRESOS          = [70, 75]
    COSTO_VENTAS      = [69]
    GASTOS_OPERATIVOS = [62, 63]
    OTROS_GASTOS      = [66, 68]

    ingresos          = []
    costo_ventas      = []
    gastos_operativos = []
    otros_gastos      = []

    for f in cuentas_capital:
        cod    = f[0]
        cuenta = {
            "cod_cuenta"   : cod,
            "nombre_cuenta": f[1],
            "tipo_cuenta"  : f[2],
            "saldo"        : abs(float(f[5]))
        }

        if cod in INGRESOS:
            cuenta["saldo"] = abs(float(f[4]) - float(f[3]))
            ingresos.append(cuenta)
        elif cod in COSTO_VENTAS:
            costo_ventas.append(cuenta)
        elif cod in GASTOS_OPERATIVOS:
            gastos_operativos.append(cuenta)
        elif cod in OTROS_GASTOS:
            otros_gastos.append(cuenta)

    total_ingresos          = sum(c["saldo"] for c in ingresos)
    total_costo_ventas      = sum(c["saldo"] for c in costo_ventas)
    utilidad_bruta          = total_ingresos - total_costo_ventas
    total_gastos_operativos = sum(c["saldo"] for c in gastos_operativos)
    utilidad_operativa      = utilidad_bruta - total_gastos_operativos
    total_otros_gastos      = sum(c["saldo"] for c in otros_gastos)
    utilidad_antes_impuestos = utilidad_operativa - total_otros_gastos

    print(f"[OK] ER generado → "
          f"Utilidad Bruta: S/ {utilidad_bruta:.2f} | "
          f"Utilidad Operativa: S/ {utilidad_operativa:.2f} | "
          f"UAI: S/ {utilidad_antes_impuestos:.2f}")

    return {
        "ingresos": {
            "cuentas": ingresos,
            "total"  : round(total_ingresos, 2)
        },
        "costo_ventas": {
            "cuentas": costo_ventas,
            "total"  : round(total_costo_ventas, 2)
        },
        "utilidad_bruta": round(utilidad_bruta, 2),
        "gastos_operativos": {
            "cuentas": gastos_operativos,
            "total"  : round(total_gastos_operativos, 2)
        },
        "utilidad_operativa": round(utilidad_operativa, 2),
        "otros_gastos": {
            "cuentas": otros_gastos,
            "total"  : round(total_otros_gastos, 2)
        },
        "utilidad_antes_impuestos": round(utilidad_antes_impuestos, 2)
    }


# ------------------------------------------------------------
# Prueba directa
# ------------------------------------------------------------

if __name__ == "__main__":
    from interpretador_ia import interpretar_texto, validar_asientos

    texto_prueba = """
    La Cia ABC inicia sus operaciones el 01/04/09.
    Los socios aportan en total S/. 10,000 en efectivo.
    El 02/04/09 se adquirieron gaseosas por S/. 4,000 al contado.
    El 15/05/09 se realizó una venta por S/. 6,000 al contado.
    """

    try:
        asientos = interpretar_texto(texto_prueba)
        asientos = validar_asientos(asientos)
        resumen  = procesar_asientos(asientos)

        if resumen["exitosos"] > 0:
            reportes = generar_reportes(mes=5, anio=2009)
            print(f"[OK] Balance generado → ID: {reportes['cod_balance']}")

            esf = generar_esf()
            print(f"[OK] ESF → Activo: S/ {esf['activo']['total']:.2f}")

            er = generar_er()
            print(f"[OK] ER → UAI: S/ {er['utilidad_antes_impuestos']:.2f}")

    except Exception as e:
        print(f"[ERROR] {e}")