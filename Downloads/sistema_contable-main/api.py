# ============================================================
# api.py
# API REST con FastAPI — expone el backend al frontend
# ============================================================

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from datetime import datetime

from detector_formato import procesar_archivo
from interpretador_ia import interpretar_texto, validar_asientos
from motor_contable import (
    procesar_asientos,
    generar_reportes,
    generar_esf,
    generar_er
)
from conexion_bd import (
    obtener_asientos,
    obtener_mayor_completo,
    obtener_cuenta
)


# ------------------------------------------------------------
# CONFIGURACIÓN
# ------------------------------------------------------------

app = FastAPI(
    title="Sistema Contable API",
    description="Backend del sistema contable — procesa archivos y genera reportes",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CARPETA_UPLOADS = "uploads_temp"
os.makedirs(CARPETA_UPLOADS, exist_ok=True)


# ------------------------------------------------------------
# ENDPOINTS GENERALES
# ------------------------------------------------------------

@app.get("/")
def inicio():
    """Verifica que la API está corriendo."""
    return {
        "mensaje": "Sistema Contable API funcionando correctamente",
        "version": "1.0.0",
        "estado" : "activo"
    }


@app.get("/estado")
def estado():
    """Health check para que el frontend verifique conexión."""
    return {"estado": "ok", "timestamp": datetime.now().isoformat()}


# ------------------------------------------------------------
# ENDPOINT PRINCIPAL — procesar archivo
# ------------------------------------------------------------

@app.post("/procesar-archivo")
async def procesar_archivo_endpoint(archivo: UploadFile = File(...)):
    """
    Recibe cualquier archivo (Excel, CSV, PDF, imagen, audio),
    lo procesa con IA y registra los asientos en la BD.
    """
    ruta_temporal = os.path.join(CARPETA_UPLOADS, archivo.filename)

    try:
        with open(ruta_temporal, "wb") as buffer:
            shutil.copyfileobj(archivo.file, buffer)

        print(f"\n[API] Archivo recibido: {archivo.filename}")

        texto_extraido = procesar_archivo(ruta_temporal)
        asientos       = interpretar_texto(texto_extraido)
        asientos       = validar_asientos(asientos)
        resumen        = procesar_asientos(asientos)

        return {
            "estado"              : "exitoso",
            "archivo"             : archivo.filename,
            "asientos_detectados" : resumen["total"],
            "asientos_registrados": resumen["exitosos"],
            "asientos_fallidos"   : resumen["fallidos"],
            "ids_asientos"        : resumen["ids_asientos"],
            "errores"             : resumen["errores"]
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(ruta_temporal):
            os.remove(ruta_temporal)


# ------------------------------------------------------------
# ENDPOINTS DE LIBROS CONTABLES
# ------------------------------------------------------------

@app.get("/asientos")
def listar_asientos():
    """Retorna todos los asientos del libro diario."""
    try:
        filas    = obtener_asientos()
        asientos = []
        for fila in filas:
            asientos.append({
                "cod_asiento": fila[0],
                "fecha"      : str(fila[1]),
                "glosa"      : fila[2],
                "saldo_debe" : float(fila[3]),
                "saldo_haber": float(fila[4]),
                "estado"     : fila[5]
            })
        return {"asientos": asientos, "total": len(asientos)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/mayor")
def listar_mayor():
    """Retorna todos los movimientos del libro mayor agrupados por cuenta."""
    try:
        filas = obtener_mayor_completo()
        mayor = {}

        for fila in filas:
            cod    = fila[0]
            nombre = fila[1]

            if cod not in mayor:
                mayor[cod] = {
                    "cod_cuenta"   : cod,
                    "nombre_cuenta": nombre,
                    "movimientos"  : [],
                    "total_debe"   : 0.0,
                    "total_haber"  : 0.0
                }

            debe  = float(fila[4])
            haber = float(fila[5])

            mayor[cod]["movimientos"].append({
                "fecha": str(fila[2]),
                "glosa": fila[3],
                "debe" : debe,
                "haber": haber
            })
            mayor[cod]["total_debe"]  += debe
            mayor[cod]["total_haber"] += haber

        return {
            "mayor"         : list(mayor.values()),
            "total_cuentas" : len(mayor)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/balance-comprobacion")
def generar_balance(mes: int, anio: int):
    """
    Genera el balance de comprobación para el mes y año indicados.
    Ejemplo: /balance-comprobacion?mes=5&anio=2009
    """
    if not (1 <= mes <= 12):
        raise HTTPException(status_code=400, detail="El mes debe estar entre 1 y 12.")
    if anio < 2000:
        raise HTTPException(status_code=400, detail="El año ingresado no es válido.")

    try:
        reportes = generar_reportes(mes=mes, anio=anio)
        return {
            "estado"           : "exitoso",
            "mes"              : mes,
            "anio"             : anio,
            "cod_balance"      : reportes["cod_balance"],
            "movimientos_mayor": reportes["mayor"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/cuenta/{cod_cuenta}")
def obtener_cuenta_endpoint(cod_cuenta: int):
    """Retorna los datos y saldos de una cuenta específica."""
    try:
        cuenta = obtener_cuenta(cod_cuenta)
        if not cuenta:
            raise HTTPException(
                status_code=404,
                detail=f"La cuenta {cod_cuenta} no existe en la base de datos."
            )
        return {
            "cod_cuenta"   : cuenta[0],
            "nombre_cuenta": cuenta[1],
            "grupo_cuenta" : cuenta[2],
            "tipo_cuenta"  : cuenta[3],
            "saldo_debe"   : float(cuenta[4]),
            "saldo_haber"  : float(cuenta[5]),
            "estado"       : cuenta[6]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ------------------------------------------------------------
# ENDPOINTS DE ESTADOS FINANCIEROS
# ------------------------------------------------------------

@app.get("/estado-situacion-financiera")
def estado_situacion_financiera():
    """
    Genera el Estado de Situación Financiera (Balance General).
    Muestra Activo, Pasivo y Patrimonio con sus totales.
    Verifica que Activo = Pasivo + Patrimonio.
    """
    try:
        esf = generar_esf()
        return {"estado": "exitoso", "esf": esf}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/estado-resultados")
def estado_resultados():
    """
    Genera el Estado de Resultados.
    Muestra en cascada:
    Ingresos → Utilidad Bruta → Utilidad Operativa → UAI.
    """
    try:
        er = generar_er()
        return {"estado": "exitoso", "er": er}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ------------------------------------------------------------
# INICIAR SERVIDOR
# ------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)