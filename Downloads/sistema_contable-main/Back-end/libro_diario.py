# ============================================================
# libro_diario.py
# Sistema Contable - Generación del Libro Diario
# ============================================================

from datetime import date
from conexion_bd import (
    obtener_conexion, cerrar_conexion,
    insertar_asiento, insertar_partida, insertar_transaccion
)


# ── Inserción desde asientos interpretados ────────────────────

def registrar_asientos_desde_interpretacion(asientos: list) -> dict:
    """
    Recibe la lista de asientos ya interpretados (por interpretador.py)
    y los inserta en la BD: ASIENTO → PARTIDA → TRANSACCION.

    Parámetros:
        asientos : list → lista de dicts con estructura:
                    {
                      "fecha": "YYYY-MM-DD",
                      "glosa": str,
                      "tipo_transaccion": str,
                      "subtipo": str,
                      "metodo_pago": "CONTADO"|"CREDITO",
                      "total_debe": float,
                      "total_haber": float,
                      "partidas": [{"codigo_cuenta", "tipo_movimiento", "monto"}, ...]
                    }

    Retorna:
        { "registrados": int, "errores": int, "detalle": list }
    """
    registrados = 0
    errores = 0
    detalle = []

    for asiento_data in asientos:
        try:
            fecha_str = asiento_data.get("fecha", str(date.today()))
            # Parsear fecha
            if isinstance(fecha_str, str):
                from datetime import datetime
                try:
                    fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
                except ValueError:
                    fecha = date.today()
            else:
                fecha = fecha_str

            glosa        = asiento_data.get("glosa", "Sin descripción")
            partidas     = asiento_data.get("partidas", [])
            total_debe   = asiento_data.get("total_debe", 0)
            total_haber  = asiento_data.get("total_haber", 0)
            tipo_trans   = asiento_data.get("tipo_transaccion", "OTRO")
            subtipo      = asiento_data.get("subtipo", "GENERAL")
            metodo       = asiento_data.get("metodo_pago", "CONTADO")
            cod_metodo   = 1 if metodo == "CONTADO" else 2

            # 1. Insertar asiento (cabecera)
            cod_asiento = insertar_asiento(
                fecha         = fecha,
                glosa         = glosa,
                total_cuentas = len(partidas),
                saldo_debe    = total_debe,
                saldo_haber   = total_haber
            )

            if not cod_asiento:
                errores += 1
                detalle.append({"glosa": glosa, "estado": "ERROR", "msg": "No se pudo insertar el asiento"})
                continue

            # 2. Insertar cada partida
            for partida in partidas:
                insertar_partida(
                    cod_asiento     = cod_asiento,
                    cod_cuenta      = partida["codigo_cuenta"],
                    tipo_movimiento = partida["tipo_movimiento"],
                    monto           = partida["monto"]
                )

            # 3. Insertar transacción
            insertar_transaccion(
                cod_asiento     = cod_asiento,
                tipo            = tipo_trans,
                subtipo         = subtipo,
                fecha           = fecha,
                monto           = total_debe,
                cod_metodo_pago = cod_metodo
            )

            registrados += 1
            detalle.append({
                "cod_asiento": cod_asiento,
                "glosa": glosa,
                "fecha": str(fecha),
                "estado": "OK"
            })

        except Exception as e:
            errores += 1
            detalle.append({
                "glosa": asiento_data.get("glosa", "?"),
                "estado": "ERROR",
                "msg": str(e)
            })

    return {
        "registrados": registrados,
        "errores": errores,
        "detalle": detalle
    }


# ── Consulta del Libro Diario ─────────────────────────────────

def obtener_libro_diario(fecha_inicio: str = None, fecha_fin: str = None) -> list:
    """
    Retorna todas las filas del Libro Diario (ASIENTO + PARTIDA + CUENTA).
    Formato listo para mostrar en frontend.

    Parámetros opcionales:
        fecha_inicio : "YYYY-MM-DD"
        fecha_fin    : "YYYY-MM-DD"

    Retorna lista de dicts:
        [
          {
            "cod_asiento", "fecha", "glosa",
            "cod_cuenta", "nombre_cuenta",
            "tipo_movimiento", "debe", "haber"
          }, ...
        ]
    """
    conexion = obtener_conexion()
    if not conexion:
        return []

    try:
        cursor = conexion.cursor()

        query = """
            SELECT
                A.COD_ASIENTO,
                A.FECHA_REGISTRO_ASIENTO,
                A.GLOSA_ASIENTO,
                P.COD_CUENTA,
                C.NOMBRE_CUENTA,
                P.TIPO_MOVIMIENTO,
                CASE WHEN P.TIPO_MOVIMIENTO = 'D' THEN P.MONTO_PARTIDA ELSE 0 END AS DEBE,
                CASE WHEN P.TIPO_MOVIMIENTO = 'H' THEN P.MONTO_PARTIDA ELSE 0 END AS HABER,
                A.ESTADO_ASIENTO
            FROM ASIENTO A
            JOIN PARTIDA P ON A.COD_ASIENTO = P.COD_ASIENTO
            JOIN CUENTA  C ON P.COD_CUENTA  = C.COD_CUENTA
        """

        params = []
        condiciones = []

        if fecha_inicio:
            condiciones.append("A.FECHA_REGISTRO_ASIENTO >= ?")
            params.append(fecha_inicio)
        if fecha_fin:
            condiciones.append("A.FECHA_REGISTRO_ASIENTO <= ?")
            params.append(fecha_fin)

        if condiciones:
            query += " WHERE " + " AND ".join(condiciones)

        query += " ORDER BY A.FECHA_REGISTRO_ASIENTO, A.COD_ASIENTO, P.TIPO_MOVIMIENTO DESC"

        cursor.execute(query, params)
        filas = cursor.fetchall()

        resultado = []
        for f in filas:
            resultado.append({
                "cod_asiento":    f[0],
                "fecha":          str(f[1]),
                "glosa":          f[2],
                "cod_cuenta":     f[3],
                "nombre_cuenta":  f[4],
                "tipo_movimiento":f[5],
                "debe":           float(f[6]),
                "haber":          float(f[7]),
                "estado":         f[8]
            })

        return resultado

    except Exception as e:
        print(f"[ERROR] obtener_libro_diario: {e}")
        return []
    finally:
        cerrar_conexion(conexion)


def obtener_resumen_diario() -> dict:
    """
    Retorna el total general de DEBE y HABER del libro diario.
    """
    conexion = obtener_conexion()
    if not conexion:
        return {}

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT
                SUM(CASE WHEN P.TIPO_MOVIMIENTO = 'D' THEN P.MONTO_PARTIDA ELSE 0 END) AS TOTAL_DEBE,
                SUM(CASE WHEN P.TIPO_MOVIMIENTO = 'H' THEN P.MONTO_PARTIDA ELSE 0 END) AS TOTAL_HABER
            FROM PARTIDA P
        """)
        fila = cursor.fetchone()
        return {
            "total_debe":  float(fila[0] or 0),
            "total_haber": float(fila[1] or 0),
            "cuadrado": round(float(fila[0] or 0), 2) == round(float(fila[1] or 0), 2)
        }
    except Exception as e:
        print(f"[ERROR] obtener_resumen_diario: {e}")
        return {}
    finally:
        cerrar_conexion(conexion)
