# ============================================================
# estado_resultados.py
# Sistema Contable - Estado de Resultados del Período
# (Estado de Ganancias y Pérdidas)
# ============================================================
# Estructura típica (método de la función):
#
#  (+) Ventas Netas / Ingresos por Servicios
#  (-) Costo de Ventas
#  ═══════════════════════════════════════════
#      UTILIDAD BRUTA
#  (-) Gastos de Ventas
#  (-) Gastos de Administración
#  ═══════════════════════════════════════════
#      UTILIDAD OPERATIVA
#  (+) Otros Ingresos (no operativos)
#  (-) Gastos Financieros
#  (+) Ingresos Financieros
#  ═══════════════════════════════════════════
#      UTILIDAD ANTES DE IMPUESTOS
#  (-) Impuesto a la Renta (29.5% en Perú)
#  ═══════════════════════════════════════════
#      UTILIDAD (PÉRDIDA) NETA DEL PERÍODO
# ============================================================

from conexion_bd import obtener_conexion, cerrar_conexion


# Rangos de cuentas por sección del Estado de Resultados
# Basado en el PCGE peruano
_SECCIONES_ER = {
    "ventas": {
        "descripcion": "Ventas Netas e Ingresos por Servicios",
        "cuentas": [70, 71, 72, 73, 74, 704],
        "naturaleza": "HABER"   # saldo esperado: HABER > DEBE
    },
    "costo_ventas": {
        "descripcion": "Costo de Ventas",
        "cuentas": [69, 691, 692, 693, 695],
        "naturaleza": "DEBE"
    },
    "gastos_ventas": {
        "descripcion": "Gastos de Ventas y Distribución",
        "cuentas": [92, 95],
        "naturaleza": "DEBE"
    },
    "gastos_administracion": {
        "descripcion": "Gastos de Administración",
        "cuentas": [91, 94],
        "naturaleza": "DEBE"
    },
    "otros_ingresos": {
        "descripcion": "Otros Ingresos Operativos",
        "cuentas": [75, 751, 752, 753, 755, 756, 759],
        "naturaleza": "HABER"
    },
    "gastos_financieros": {
        "descripcion": "Gastos Financieros",
        "cuentas": [67, 671, 672, 673, 676],
        "naturaleza": "DEBE"
    },
    "ingresos_financieros": {
        "descripcion": "Ingresos Financieros",
        "cuentas": [77, 771, 772, 773, 775, 776, 779],
        "naturaleza": "HABER"
    },
}

# Tasa IR vigente en Perú
TASA_IR = 0.295


def _obtener_saldo_cuentas(cursor, codigos: list) -> float:
    """Suma el saldo neto de una lista de cuentas."""
    if not codigos:
        return 0.0

    placeholders = ",".join(["?" for _ in codigos])
    cursor.execute(f"""
        SELECT
            ISNULL(SUM(SALDO_DEBE_CUENTA), 0),
            ISNULL(SUM(SALDO_HABER_CUENTA), 0)
        FROM CUENTA
        WHERE COD_CUENTA IN ({placeholders})
    """, codigos)
    fila = cursor.fetchone()
    return float(fila[0] or 0), float(fila[1] or 0)


def obtener_estado_resultados(fecha_inicio: str = None, fecha_fin: str = None) -> dict:
    """
    Genera el Estado de Resultados del Período.

    Parámetros:
        fecha_inicio : str "YYYY-MM-DD" (opcional)
        fecha_fin    : str "YYYY-MM-DD" (opcional)

    Retorna dict con la estructura completa del estado de resultados.
    """
    from datetime import date

    if fecha_inicio is None:
        fecha_inicio = f"{date.today().year}-01-01"
    if fecha_fin is None:
        fecha_fin = str(date.today())

    conexion = obtener_conexion()
    if not conexion:
        return {"error": "No se pudo conectar a la BD"}

    try:
        cursor = conexion.cursor()

        # ── 1. INGRESOS POR VENTAS ────────────────────────────
        debe_v, haber_v = _obtener_saldo_cuentas(
            cursor, _SECCIONES_ER["ventas"]["cuentas"])
        ventas_netas = round(haber_v - debe_v, 2)

        # Detalle de ventas
        cursor.execute("""
            SELECT COD_CUENTA, NOMBRE_CUENTA, SALDO_DEBE_CUENTA, SALDO_HABER_CUENTA
            FROM CUENTA
            WHERE COD_CUENTA IN (70,701,702,703,704,709,71,711,712,713,72,73,74)
              AND (SALDO_DEBE_CUENTA > 0 OR SALDO_HABER_CUENTA > 0)
            ORDER BY COD_CUENTA
        """)
        detalle_ventas = [
            {
                "cod_cuenta": f[0],
                "nombre": f[1],
                "monto": round(float(f[3] or 0) - float(f[2] or 0), 2)
            }
            for f in cursor.fetchall()
        ]

        # ── 2. COSTO DE VENTAS ────────────────────────────────
        debe_cv, haber_cv = _obtener_saldo_cuentas(
            cursor, _SECCIONES_ER["costo_ventas"]["cuentas"])
        costo_ventas = round(debe_cv - haber_cv, 2)

        cursor.execute("""
            SELECT COD_CUENTA, NOMBRE_CUENTA, SALDO_DEBE_CUENTA, SALDO_HABER_CUENTA
            FROM CUENTA
            WHERE COD_CUENTA IN (69,691,6911,692,693,695)
              AND (SALDO_DEBE_CUENTA > 0 OR SALDO_HABER_CUENTA > 0)
            ORDER BY COD_CUENTA
        """)
        detalle_costo_ventas = [
            {
                "cod_cuenta": f[0],
                "nombre": f[1],
                "monto": round(float(f[2] or 0) - float(f[3] or 0), 2)
            }
            for f in cursor.fetchall()
        ]

        utilidad_bruta = round(ventas_netas - costo_ventas, 2)

        # ── 3. GASTOS OPERATIVOS ──────────────────────────────
        # Gastos de Ventas (92, 95)
        debe_gv, haber_gv = _obtener_saldo_cuentas(cursor, [92, 95])
        gastos_ventas = round(debe_gv - haber_gv, 2)

        cursor.execute("""
            SELECT COD_CUENTA, NOMBRE_CUENTA, SALDO_DEBE_CUENTA, SALDO_HABER_CUENTA
            FROM CUENTA
            WHERE COD_CUENTA IN (92,95)
              AND (SALDO_DEBE_CUENTA > 0 OR SALDO_HABER_CUENTA > 0)
            ORDER BY COD_CUENTA
        """)
        detalle_gastos_ventas = [
            {"cod_cuenta": f[0], "nombre": f[1],
             "monto": round(float(f[2] or 0) - float(f[3] or 0), 2)}
            for f in cursor.fetchall()
        ]

        # Gastos de Administración (91, 94)
        debe_ga, haber_ga = _obtener_saldo_cuentas(cursor, [91, 94])
        gastos_admin = round(debe_ga - haber_ga, 2)

        cursor.execute("""
            SELECT COD_CUENTA, NOMBRE_CUENTA, SALDO_DEBE_CUENTA, SALDO_HABER_CUENTA
            FROM CUENTA
            WHERE COD_CUENTA IN (91,94)
              AND (SALDO_DEBE_CUENTA > 0 OR SALDO_HABER_CUENTA > 0)
            ORDER BY COD_CUENTA
        """)
        detalle_gastos_admin = [
            {"cod_cuenta": f[0], "nombre": f[1],
             "monto": round(float(f[2] or 0) - float(f[3] or 0), 2)}
            for f in cursor.fetchall()
        ]

        utilidad_operativa = round(utilidad_bruta - gastos_ventas - gastos_admin, 2)

        # ── 4. OTROS INGRESOS / EGRESOS ───────────────────────
        # Otros ingresos no operativos (75x)
        debe_oi, haber_oi = _obtener_saldo_cuentas(cursor, [75, 751, 752, 753, 755, 756, 759])
        otros_ingresos = round(haber_oi - debe_oi, 2)

        # Gastos financieros (67x)
        debe_gf, haber_gf = _obtener_saldo_cuentas(cursor, [67, 671, 672, 673, 676])
        gastos_financieros = round(debe_gf - haber_gf, 2)

        # Ingresos financieros (77x)
        debe_if, haber_if = _obtener_saldo_cuentas(cursor, [77, 771, 772, 773, 775, 776, 779])
        ingresos_financieros = round(haber_if - debe_if, 2)

        utilidad_antes_ir = round(
            utilidad_operativa
            + otros_ingresos
            - gastos_financieros
            + ingresos_financieros,
            2
        )

        # ── 5. IMPUESTO A LA RENTA ────────────────────────────
        # Solo si hay utilidad positiva
        ir = round(max(0, utilidad_antes_ir) * TASA_IR, 2)

        # ── 6. UTILIDAD / PÉRDIDA NETA ────────────────────────
        utilidad_neta = round(utilidad_antes_ir - ir, 2)

        return {
            "periodo": {
                "fecha_inicio": fecha_inicio,
                "fecha_fin":    fecha_fin
            },
            "ingresos": {
                "ventas_netas":   ventas_netas,
                "detalle":        detalle_ventas,
            },
            "costo_ventas": {
                "monto":   costo_ventas,
                "detalle": detalle_costo_ventas
            },
            "utilidad_bruta": utilidad_bruta,
            "gastos_operativos": {
                "gastos_ventas": {
                    "monto":   gastos_ventas,
                    "detalle": detalle_gastos_ventas
                },
                "gastos_administracion": {
                    "monto":   gastos_admin,
                    "detalle": detalle_gastos_admin
                },
                "total_gastos_operativos": round(gastos_ventas + gastos_admin, 2)
            },
            "utilidad_operativa":   utilidad_operativa,
            "otros": {
                "otros_ingresos":       otros_ingresos,
                "gastos_financieros":   gastos_financieros,
                "ingresos_financieros": ingresos_financieros
            },
            "utilidad_antes_impuestos": utilidad_antes_ir,
            "impuesto_renta": {
                "tasa":  TASA_IR,
                "monto": ir
            },
            "utilidad_neta": utilidad_neta,
            "resultado": "UTILIDAD" if utilidad_neta >= 0 else "PÉRDIDA"
        }

    except Exception as e:
        print(f"[ERROR] obtener_estado_resultados: {e}")
        return {"error": str(e)}
    finally:
        cerrar_conexion(conexion)
