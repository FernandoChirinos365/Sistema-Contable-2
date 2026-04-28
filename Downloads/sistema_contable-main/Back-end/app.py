# ============================================================
# app.py
# Sistema Contable - API Principal (FastAPI)
# ============================================================
# Endpoints:
#   POST /interpretar         → interpreta texto y guarda asientos
#   GET  /diario              → Libro Diario
#   GET  /mayor               → Libro Mayor completo
#   GET  /mayor/{cod_cuenta}  → Libro Mayor de una cuenta
#   GET  /balance             → Balance de Comprobación
#   GET  /situacion           → Estado de Situación Financiera
#   GET  /resultados          → Estado de Resultados
#   GET  /exportar/excel      → Descarga Excel
#   GET  /exportar/pdf        → Descarga PDF
#   GET  /cuentas             → Lista plan de cuentas
#   GET  /health              → Estado del servicio
# ============================================================

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional, List
import io

# Módulos del sistema
from interpretador import interpretar_texto
from libro_diario import (
    registrar_asientos_desde_interpretacion,
    obtener_libro_diario,
    obtener_resumen_diario
)
from libro_mayor import obtener_mayor_agrupado, obtener_libro_mayor
from balance_comprobacion import (
    obtener_balance_comprobacion,
    obtener_historial_balances,
    obtener_detalle_balance
)
from estado_situacion_financiera import obtener_estado_situacion_financiera
from estado_resultados import obtener_estado_resultados
from exportar import exportar_excel, exportar_pdf
from plan_cuentas import PLAN_CUENTAS
from conexion_bd import probar_conexion, insertar_cuenta


# ── Inicialización ────────────────────────────────────────────
app = FastAPI(
    title="Sistema Contable API",
    description="API backend para el sistema contable automatizado",
    version="1.0.0"
)

# CORS: permitir peticiones desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*", "http://127.0.0.1:5500", "http://localhost:5500"],       # En producción, especifica el origen del frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Modelos Pydantic ──────────────────────────────────────────
class TextoContableRequest(BaseModel):
    texto: str
    guardar: bool = True       # Si True → guarda en BD; False → solo interpreta


class ExportRequest(BaseModel):
    tablas: Optional[List[str]] = None   # None = todas


# ── Startup: cargar plan de cuentas en BD ────────────────────
@app.on_event("startup")
async def startup_event():
    """Al iniciar, sincroniza el plan de cuentas en la base de datos."""
    print("[Startup] Sincronizando plan de cuentas en BD...")
    for cod, info in PLAN_CUENTAS.items():
        insertar_cuenta(
            cod_cuenta=cod,
            nombre_cuenta=info["nombre"],
            grupo_cuenta=info["grupo"],
            tipo_cuenta=info["tipo"]
        )
    print("[Startup] Plan de cuentas sincronizado.")


# ── Health check ──────────────────────────────────────────────
@app.get("/health", tags=["Sistema"])
def health():
    """Verifica que el servicio y la BD estén operativos."""
    from conexion_bd import obtener_conexion, cerrar_conexion
    conexion = obtener_conexion()
    bd_ok = conexion is not None
    if conexion:
        cerrar_conexion(conexion)
    return {
        "estado":  "OK" if bd_ok else "ERROR",
        "bd":      "conectada" if bd_ok else "sin conexión",
        "version": "1.0.0"
    }


# ── Plan de Cuentas ───────────────────────────────────────────
@app.get("/cuentas", tags=["Catálogo"])
def listar_cuentas(buscar: Optional[str] = None):
    """
    Retorna el plan de cuentas completo.
    Parámetro opcional ?buscar=texto para filtrar por nombre.
    """
    resultado = []
    for cod, info in sorted(PLAN_CUENTAS.items()):
        if buscar and buscar.lower() not in info["nombre"].lower():
            continue
        resultado.append({
            "codigo": cod,
            "nombre": info["nombre"],
            "grupo":  info["grupo"],
            "tipo":   info["tipo"]
        })
    return {"total": len(resultado), "cuentas": resultado}


# ── Interpretar y Registrar ───────────────────────────────────
@app.post("/interpretar", tags=["Contabilización"])
def interpretar_y_registrar(request: TextoContableRequest):
    """
    Recibe el texto transcrito del enunciado contable,
    lo interpreta con IA y (opcionalmente) lo guarda en BD.

    Body:
        { "texto": "...", "guardar": true }
    """
    if not request.texto.strip():
        raise HTTPException(status_code=400, detail="El texto no puede estar vacío.")

    # 1. Interpretar con IA
    interpretacion = interpretar_texto(request.texto)

    if "error" in interpretacion and not interpretacion.get("asientos"):
        raise HTTPException(status_code=422, detail=interpretacion["error"])

    resultado = {
        "interpretacion": interpretacion,
        "guardado": False,
        "detalle_guardado": None
    }

    # 2. Guardar si se solicita
    if request.guardar and interpretacion.get("asientos"):
        detalle = registrar_asientos_desde_interpretacion(interpretacion["asientos"])
        resultado["guardado"] = True
        resultado["detalle_guardado"] = detalle

    return resultado


# ── Libro Diario ──────────────────────────────────────────────
@app.get("/diario", tags=["Libros Contables"])
def libro_diario(
    fecha_inicio: Optional[str] = Query(None, description="YYYY-MM-DD"),
    fecha_fin:    Optional[str] = Query(None, description="YYYY-MM-DD")
):
    """
    Retorna el Libro Diario completo.
    Filtros opcionales por fecha de inicio y fin.
    """
    datos   = obtener_libro_diario(fecha_inicio, fecha_fin)
    resumen = obtener_resumen_diario()
    return {
        "total_registros": len(datos),
        "resumen": resumen,
        "datos":   datos
    }


# ── Libro Mayor ───────────────────────────────────────────────
@app.get("/mayor", tags=["Libros Contables"])
def libro_mayor_completo():
    """Retorna el Libro Mayor agrupado por cuenta con totales."""
    datos = obtener_mayor_agrupado()
    return {
        "total_cuentas": len(datos),
        "cuentas": datos
    }


@app.get("/mayor/{cod_cuenta}", tags=["Libros Contables"])
def libro_mayor_cuenta(cod_cuenta: int):
    """Retorna el Libro Mayor de una cuenta específica."""
    datos = obtener_libro_mayor(cod_cuenta)
    if not datos:
        raise HTTPException(status_code=404,
                            detail=f"No se encontraron movimientos para la cuenta {cod_cuenta}")
    return {
        "cod_cuenta": cod_cuenta,
        "total_movimientos": len(datos),
        "movimientos": datos
    }


# ── Balance de Comprobación ───────────────────────────────────
@app.get("/balance", tags=["Estados Financieros"])
def balance_comprobacion(
    mes:  Optional[int] = Query(None, description="Mes 1-12"),
    anio: Optional[int] = Query(None, description="Año ej. 2024")
):
    """Genera y retorna el Balance de Comprobación."""
    datos = obtener_balance_comprobacion(mes, anio)
    return datos


@app.get("/balance/historial", tags=["Estados Financieros"])
def historial_balances():
    """Retorna todos los balances de comprobación guardados."""
    return {"balances": obtener_historial_balances()}


@app.get("/balance/{cod_balance}", tags=["Estados Financieros"])
def detalle_balance(cod_balance: int):
    """Retorna el detalle de un balance específico."""
    datos = obtener_detalle_balance(cod_balance)
    if "error" in datos:
        raise HTTPException(status_code=404, detail=datos["error"])
    return datos


# ── Estado de Situación Financiera ────────────────────────────
@app.get("/situacion", tags=["Estados Financieros"])
def estado_situacion(
    fecha_corte: Optional[str] = Query(None, description="YYYY-MM-DD")
):
    """Retorna el Estado de Situación Financiera (Balance General)."""
    datos = obtener_estado_situacion_financiera(fecha_corte)
    return datos


# ── Estado de Resultados ──────────────────────────────────────
@app.get("/resultados", tags=["Estados Financieros"])
def estado_resultados(
    fecha_inicio: Optional[str] = Query(None, description="YYYY-MM-DD"),
    fecha_fin:    Optional[str] = Query(None, description="YYYY-MM-DD")
):
    """Retorna el Estado de Resultados del Período."""
    datos = obtener_estado_resultados(fecha_inicio, fecha_fin)
    if "error" in datos:
        raise HTTPException(status_code=500, detail=datos["error"])
    return datos


# ── Exportaciones ─────────────────────────────────────────────
@app.get("/exportar/excel", tags=["Exportación"])
def descargar_excel(
    tablas: Optional[str] = Query(
        None,
        description="Tablas separadas por coma: diario,mayor,balance,situacion,resultados"
    )
):
    """
    Descarga un archivo Excel con las tablas contables.
    Sin parámetros → descarga todas las tablas.
    """
    lista_tablas = [t.strip() for t in tablas.split(",")] if tablas else None
    contenido = exportar_excel(lista_tablas)

    return StreamingResponse(
        io.BytesIO(contenido),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition": "attachment; filename=sistema_contable.xlsx"
        }
    )


@app.get("/exportar/pdf", tags=["Exportación"])
def descargar_pdf(
    tablas: Optional[str] = Query(
        None,
        description="Tablas separadas por coma: diario,mayor,balance,situacion,resultados"
    )
):
    """
    Descarga un archivo PDF con las tablas contables.
    Sin parámetros → descarga todas las tablas.
    """
    lista_tablas = [t.strip() for t in tablas.split(",")] if tablas else None
    contenido = exportar_pdf(lista_tablas)

    return StreamingResponse(
        io.BytesIO(contenido),
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=sistema_contable.pdf"
        }
    )


# ── Punto de entrada ─────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
