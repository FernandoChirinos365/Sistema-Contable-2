# ============================================================
# exportar.py
# Sistema Contable - Exportación a Excel y PDF
# ============================================================
# Genera archivos Excel (.xlsx) y PDF con todas las tablas
# contables: Libro Diario, Libro Mayor, Balance Comprobación,
# Estado de Situación Financiera, Estado de Resultados.
# ============================================================

import io
import os
from datetime import date

# Excel
from openpyxl import Workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter

# PDF
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph,
    Spacer, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# Módulos del sistema
from libro_diario import obtener_libro_diario
from libro_mayor import obtener_mayor_agrupado
from balance_comprobacion import obtener_balance_comprobacion
from estado_situacion_financiera import obtener_estado_situacion_financiera
from estado_resultados import obtener_estado_resultados


# ── Paleta de colores Excel ───────────────────────────────────
COLOR_HEADER  = "1F4E79"  # Azul oscuro
COLOR_SUBHEAD = "2E75B6"  # Azul medio
COLOR_ALT_ROW = "DEEAF1"  # Azul claro (filas alternas)
COLOR_TOTAL   = "FFD700"  # Dorado (totales)
COLOR_WHITE   = "FFFFFF"

_thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)


# ════════════════════════════════════════════════════════════
# EXCEL
# ════════════════════════════════════════════════════════════

def _estilo_header(ws, fila: int, columnas: int, titulo: str, color: str = COLOR_HEADER):
    ws.merge_cells(start_row=fila, start_column=1,
                   end_row=fila, end_column=columnas)
    celda = ws.cell(row=fila, column=1, value=titulo)
    celda.font = Font(bold=True, color=COLOR_WHITE, size=12)
    celda.fill = PatternFill("solid", fgColor=color)
    celda.alignment = Alignment(horizontal="center", vertical="center")


def _encabezados_col(ws, fila: int, encabezados: list, color: str = COLOR_SUBHEAD):
    for col, texto in enumerate(encabezados, 1):
        c = ws.cell(row=fila, column=col, value=texto)
        c.font = Font(bold=True, color=COLOR_WHITE)
        c.fill = PatternFill("solid", fgColor=color)
        c.alignment = Alignment(horizontal="center")
        c.border = _thin_border


def _fila_datos(ws, fila: int, datos: list, alt: bool = False):
    color_bg = COLOR_ALT_ROW if alt else COLOR_WHITE
    for col, valor in enumerate(datos, 1):
        c = ws.cell(row=fila, column=col, value=valor)
        c.fill = PatternFill("solid", fgColor=color_bg)
        c.border = _thin_border
        if isinstance(valor, float):
            c.number_format = '#,##0.00'
            c.alignment = Alignment(horizontal="right")


def _fila_total(ws, fila: int, datos: list):
    for col, valor in enumerate(datos, 1):
        c = ws.cell(row=fila, column=col, value=valor)
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor=COLOR_TOTAL)
        c.border = _thin_border
        if isinstance(valor, float):
            c.number_format = '#,##0.00'
            c.alignment = Alignment(horizontal="right")


def _autoajustar(ws, num_cols: int):
    for col in range(1, num_cols + 1):
        max_len = 0
        col_letter = get_column_letter(col)
        for row in ws.iter_rows(min_col=col, max_col=col):
            for cell in row:
                try:
                    if cell.value:
                        max_len = max(max_len, len(str(cell.value)))
                except:
                    pass
        ws.column_dimensions[col_letter].width = min(max_len + 4, 40)


# ── Hojas individuales ────────────────────────────────────────

def _hoja_libro_diario(wb: Workbook):
    ws = wb.create_sheet("Libro Diario")
    datos = obtener_libro_diario()
    encabs = ["Asiento", "Fecha", "Glosa", "Cta.", "Nombre Cuenta", "D/H", "DEBE (S/)", "HABER (S/)"]
    _estilo_header(ws, 1, len(encabs), "LIBRO DIARIO")
    _encabezados_col(ws, 2, encabs)

    fila = 3
    alt = False
    total_debe = total_haber = 0.0

    for d in datos:
        _fila_datos(ws, fila, [
            d["cod_asiento"], d["fecha"], d["glosa"],
            d["cod_cuenta"], d["nombre_cuenta"], d["tipo_movimiento"],
            d["debe"] or None, d["haber"] or None
        ], alt)
        total_debe  += d["debe"]
        total_haber += d["haber"]
        alt = not alt
        fila += 1

    _fila_total(ws, fila, ["", "", "", "", "", "TOTAL",
                            round(total_debe, 2), round(total_haber, 2)])
    _autoajustar(ws, len(encabs))


def _hoja_libro_mayor(wb: Workbook):
    ws = wb.create_sheet("Libro Mayor")
    mayor = obtener_mayor_agrupado()
    fila = 1

    for cuenta in mayor:
        encabs = ["Fecha", "Glosa", "DEBE (S/)", "HABER (S/)", "Saldo Acum."]
        titulo = f"[{cuenta['cod_cuenta']}] {cuenta['nombre_cuenta']}"
        _estilo_header(ws, fila, len(encabs), titulo)
        fila += 1
        _encabezados_col(ws, fila, encabs)
        fila += 1

        alt = False
        for mov in cuenta["movimientos"]:
            _fila_datos(ws, fila, [
                mov["fecha"], mov["glosa"],
                mov["debe"] or None, mov["haber"] or None, mov["saldo_acumulado"]
            ], alt)
            alt = not alt
            fila += 1

        _fila_total(ws, fila, [
            "TOTAL", "",
            cuenta["total_debe"], cuenta["total_haber"],
            cuenta["saldo_final"]
        ])
        fila += 2  # espacio entre cuentas

    _autoajustar(ws, 5)


def _hoja_balance_comprobacion(wb: Workbook):
    ws = wb.create_sheet("Balance Comprobación")
    bal = obtener_balance_comprobacion()
    encabs = ["Cta.", "Nombre de la Cuenta", "DEBE (S/)", "HABER (S/)"]
    _estilo_header(ws, 1, len(encabs),
                   f"BALANCE DE COMPROBACIÓN  ·  {bal['periodo']}")
    _encabezados_col(ws, 2, encabs)

    fila = 3
    alt = False
    for d in bal["detalle"]:
        _fila_datos(ws, fila, [
            d["cod_cuenta"], d["nombre_cuenta"],
            d["debe"] or None, d["haber"] or None
        ], alt)
        alt = not alt
        fila += 1

    _fila_total(ws, fila, ["", "TOTAL", bal["total_debe"], bal["total_haber"]])
    ws.cell(row=fila + 1, column=1,
            value=f"Estado: {bal['estado']}").font = Font(bold=True)
    _autoajustar(ws, len(encabs))


def _hoja_esf(wb: Workbook):
    ws = wb.create_sheet("Situación Financiera")
    esf = obtener_estado_situacion_financiera()

    ws.column_dimensions["A"].width = 8
    ws.column_dimensions["B"].width = 35
    ws.column_dimensions["C"].width = 15
    ws.column_dimensions["D"].width = 8
    ws.column_dimensions["E"].width = 35
    ws.column_dimensions["F"].width = 15

    fila = 1
    ws.merge_cells("A1:F1")
    c = ws["A1"]
    c.value = f"ESTADO DE SITUACIÓN FINANCIERA  ·  Al {esf['fecha_corte']}"
    c.font = Font(bold=True, color=COLOR_WHITE, size=12)
    c.fill = PatternFill("solid", fgColor=COLOR_HEADER)
    c.alignment = Alignment(horizontal="center")

    fila = 2

    def _seccion_izq(titulo: str, items: list, total_label: str, total: float):
        nonlocal fila
        ws.cell(row=fila, column=1, value=titulo).font = Font(bold=True, color=COLOR_WHITE)
        ws.cell(row=fila, column=1).fill = PatternFill("solid", fgColor=COLOR_SUBHEAD)
        ws.merge_cells(start_row=fila, start_column=1, end_row=fila, end_column=3)
        fila += 1
        for item in items:
            ws.cell(row=fila, column=2, value=item["nombre_cuenta"])
            c = ws.cell(row=fila, column=3, value=item["valor"])
            c.number_format = '#,##0.00'
            fila += 1
        ws.cell(row=fila, column=2, value=total_label).font = Font(bold=True)
        c = ws.cell(row=fila, column=3, value=total)
        c.font = Font(bold=True)
        c.number_format = '#,##0.00'
        fila += 1

    fila_der = [2]

    def _seccion_der(titulo: str, items: list, total_label: str, total: float):
        f = fila_der[0]
        ws.cell(row=f, column=4, value=titulo).font = Font(bold=True, color=COLOR_WHITE)
        ws.cell(row=f, column=4).fill = PatternFill("solid", fgColor=COLOR_SUBHEAD)
        ws.merge_cells(start_row=f, start_column=4, end_row=f, end_column=6)
        f += 1
        for item in items:
            ws.cell(row=f, column=5, value=item["nombre_cuenta"])
            c = ws.cell(row=f, column=6, value=item["valor"])
            c.number_format = '#,##0.00'
            f += 1
        ws.cell(row=f, column=5, value=total_label).font = Font(bold=True)
        c = ws.cell(row=f, column=6, value=total)
        c.font = Font(bold=True)
        c.number_format = '#,##0.00'
        fila_der[0] = f + 1

    _seccion_izq("ACTIVO CORRIENTE",
                 esf["activo"]["corriente"],
                 "Total Activo Corriente",
                 esf["activo"]["total_corriente"])

    _seccion_izq("ACTIVO NO CORRIENTE",
                 esf["activo"]["no_corriente"],
                 "Total Activo No Corriente",
                 esf["activo"]["total_no_corriente"])

    _seccion_der("PASIVO CORRIENTE",
                 esf["pasivo"]["corriente"],
                 "Total Pasivo Corriente",
                 esf["pasivo"]["total_corriente"])

    _seccion_der("PASIVO NO CORRIENTE",
                 esf["pasivo"]["no_corriente"],
                 "Total Pasivo No Corriente",
                 esf["pasivo"]["total_no_corriente"])

    _seccion_der("PATRIMONIO",
                 esf["patrimonio"]["detalle"],
                 "Resultado del Ejercicio",
                 esf["patrimonio"]["resultado_ejercicio"])

    # Totales finales
    max_fila = max(fila, fila_der[0]) + 1
    ws.cell(row=max_fila, column=2, value="TOTAL ACTIVO").font = Font(bold=True)
    c = ws.cell(row=max_fila, column=3, value=esf["activo"]["total_activo"])
    c.font = Font(bold=True)
    c.number_format = '#,##0.00'
    c.fill = PatternFill("solid", fgColor=COLOR_TOTAL)

    ws.cell(row=max_fila, column=5, value="TOTAL PASIVO + PATRIMONIO").font = Font(bold=True)
    c = ws.cell(row=max_fila, column=6, value=esf["total_pasivo_patrimonio"])
    c.font = Font(bold=True)
    c.number_format = '#,##0.00'
    c.fill = PatternFill("solid", fgColor=COLOR_TOTAL)


def _hoja_estado_resultados(wb: Workbook):
    ws = wb.create_sheet("Estado de Resultados")
    er = obtener_estado_resultados()

    encabs = ["Descripción", "Monto (S/)"]
    _estilo_header(ws, 1, len(encabs),
                   f"ESTADO DE RESULTADOS  ·  {er['periodo']['fecha_inicio']} al {er['periodo']['fecha_fin']}")
    _encabezados_col(ws, 2, encabs)

    filas_datos = [
        ("Ventas Netas / Ingresos por Servicios", er["ingresos"]["ventas_netas"]),
        ("(-) Costo de Ventas",                    -er["costo_ventas"]["monto"]),
        ("UTILIDAD BRUTA",                          er["utilidad_bruta"]),
        ("(-) Gastos de Ventas",                   -er["gastos_operativos"]["gastos_ventas"]["monto"]),
        ("(-) Gastos de Administración",            -er["gastos_operativos"]["gastos_administracion"]["monto"]),
        ("UTILIDAD OPERATIVA",                      er["utilidad_operativa"]),
        ("(+) Otros Ingresos",                      er["otros"]["otros_ingresos"]),
        ("(-) Gastos Financieros",                 -er["otros"]["gastos_financieros"]),
        ("(+) Ingresos Financieros",                er["otros"]["ingresos_financieros"]),
        ("UTILIDAD ANTES DE IMPUESTOS",             er["utilidad_antes_impuestos"]),
        (f"(-) Impuesto a la Renta ({er['impuesto_renta']['tasa']*100:.1f}%)",
                                                   -er["impuesto_renta"]["monto"]),
        (f"{er['resultado']} NETA DEL PERÍODO",    er["utilidad_neta"]),
    ]

    totales_rows = {2, 5, 8, 11}  # índices 0-based de filas de subtotal/total

    for idx, (desc, monto) in enumerate(filas_datos):
        row = idx + 3
        if idx in totales_rows:
            _fila_total(ws, row, [desc, monto])
        else:
            _fila_datos(ws, row, [desc, monto], idx % 2 == 0)

    ws.column_dimensions["A"].width = 45
    ws.column_dimensions["B"].width = 18


# ── API pública Excel ─────────────────────────────────────────

def exportar_excel(tablas: list = None) -> bytes:
    """
    Genera un archivo Excel en memoria con las tablas solicitadas.

    Parámetros:
        tablas : list de str → subconjunto a incluir.
                Valores: "diario", "mayor", "balance",
                         "situacion", "resultados"
                Si None → todas.

    Retorna: bytes del archivo .xlsx
    """
    if tablas is None:
        tablas = ["diario", "mayor", "balance", "situacion", "resultados"]

    wb = Workbook()
    # Eliminar hoja por defecto
    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]

    mapa = {
        "diario":    _hoja_libro_diario,
        "mayor":     _hoja_libro_mayor,
        "balance":   _hoja_balance_comprobacion,
        "situacion": _hoja_esf,
        "resultados": _hoja_estado_resultados,
    }

    for tabla in tablas:
        if tabla in mapa:
            mapa[tabla](wb)

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf.read()


# ════════════════════════════════════════════════════════════
# PDF
# ════════════════════════════════════════════════════════════

_AZUL    = colors.HexColor("#1F4E79")
_AZUL_M  = colors.HexColor("#2E75B6")
_AZUL_CL = colors.HexColor("#DEEAF1")
_DORADO  = colors.HexColor("#FFD700")

styles = getSampleStyleSheet()
_title_style = ParagraphStyle("titulo", parent=styles["Heading1"],
                               textColor=colors.white,
                               backColor=_AZUL,
                               alignment=TA_CENTER,
                               fontSize=13, spaceAfter=6)
_sub_style = ParagraphStyle("subtitulo", parent=styles["Normal"],
                              fontSize=10, spaceAfter=4)


def _pdf_tabla(datos: list, encabezados: list, col_widths=None) -> Table:
    filas = [encabezados] + datos
    t = Table(filas, colWidths=col_widths, repeatRows=1)
    style = TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),  _AZUL_M),
        ("TEXTCOLOR",  (0, 0), (-1, 0),  colors.white),
        ("FONTNAME",   (0, 0), (-1, 0),  "Helvetica-Bold"),
        ("FONTSIZE",   (0, 0), (-1, 0),  9),
        ("ALIGN",      (0, 0), (-1, -1), "CENTER"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, _AZUL_CL]),
        ("GRID",       (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE",   (0, 1), (-1, -1), 8),
    ])
    t.setStyle(style)
    return t


def _pdf_libro_diario() -> list:
    datos_bd = obtener_libro_diario()
    elementos = [Paragraph("LIBRO DIARIO", _title_style), Spacer(1, 0.3 * cm)]

    encabs = ["Asiento", "Fecha", "Glosa", "Cta.", "Cuenta", "D/H", "DEBE", "HABER"]
    filas = []
    for d in datos_bd:
        filas.append([
            str(d["cod_asiento"]), d["fecha"], d["glosa"][:30],
            str(d["cod_cuenta"]), d["nombre_cuenta"][:25],
            d["tipo_movimiento"],
            f"S/ {d['debe']:,.2f}" if d["debe"] else "",
            f"S/ {d['haber']:,.2f}" if d["haber"] else ""
        ])

    elementos.append(_pdf_tabla(filas, encabs,
                                col_widths=[1.2*cm, 2*cm, 5*cm, 1*cm, 5*cm, 0.8*cm, 2.5*cm, 2.5*cm]))
    return elementos


def _pdf_libro_mayor() -> list:
    mayor = obtener_mayor_agrupado()
    elementos = [Paragraph("LIBRO MAYOR", _title_style), Spacer(1, 0.3*cm)]

    for cuenta in mayor:
        titulo = f"[{cuenta['cod_cuenta']}] {cuenta['nombre_cuenta']}"
        elementos.append(Paragraph(titulo, _sub_style))
        encabs = ["Fecha", "Glosa", "DEBE", "HABER", "Saldo"]
        filas = []
        for mov in cuenta["movimientos"]:
            filas.append([
                mov["fecha"], mov["glosa"][:35],
                f"S/ {mov['debe']:,.2f}" if mov["debe"] else "",
                f"S/ {mov['haber']:,.2f}" if mov["haber"] else "",
                f"S/ {mov['saldo_acumulado']:,.2f}"
            ])
        filas.append([
            "TOTAL", "",
            f"S/ {cuenta['total_debe']:,.2f}",
            f"S/ {cuenta['total_haber']:,.2f}",
            f"S/ {cuenta['saldo_final']:,.2f}"
        ])
        elementos.append(_pdf_tabla(filas, encabs,
                                    col_widths=[2*cm, 8*cm, 3*cm, 3*cm, 3*cm]))
        elementos.append(Spacer(1, 0.4*cm))

    return elementos


def _pdf_balance_comprobacion() -> list:
    bal = obtener_balance_comprobacion()
    elementos = [
        Paragraph(f"BALANCE DE COMPROBACIÓN  ·  {bal['periodo']}", _title_style),
        Spacer(1, 0.3*cm)
    ]
    encabs = ["Cta.", "Nombre de Cuenta", "DEBE", "HABER"]
    filas = [
        [str(d["cod_cuenta"]), d["nombre_cuenta"],
         f"S/ {d['debe']:,.2f}", f"S/ {d['haber']:,.2f}"]
        for d in bal["detalle"]
    ]
    filas.append(["", "TOTAL",
                  f"S/ {bal['total_debe']:,.2f}",
                  f"S/ {bal['total_haber']:,.2f}"])
    elementos.append(_pdf_tabla(filas, encabs,
                                col_widths=[1.5*cm, 10*cm, 3.5*cm, 3.5*cm]))
    elementos.append(Paragraph(f"Estado: {bal['estado']}", styles["Normal"]))
    return elementos


def _pdf_esf() -> list:
    esf = obtener_estado_situacion_financiera()
    elementos = [
        Paragraph(f"ESTADO DE SITUACIÓN FINANCIERA  ·  Al {esf['fecha_corte']}", _title_style),
        Spacer(1, 0.3*cm)
    ]

    filas = []

    def _bloque(titulo, items, total_label, total):
        filas.append([f"── {titulo}", "", "", ""])
        for item in items:
            filas.append(["", item["nombre_cuenta"], f"S/ {item['valor']:,.2f}", ""])
        filas.append(["", total_label, "", f"S/ {total:,.2f}"])

    # Columnas: [Sección Activo | Monto Activo | Sección Pasivo/Patr. | Monto]
    # Simplificado: una tabla de 4 columnas
    filas.append(["ACTIVO", "", "PASIVO", ""])
    _bloque("Activo Corriente",
            esf["activo"]["corriente"],
            "Total Activo Corriente",
            esf["activo"]["total_corriente"])
    _bloque("Activo No Corriente",
            esf["activo"]["no_corriente"],
            "Total Activo No Corriente",
            esf["activo"]["total_no_corriente"])

    filas_derecha = []
    filas_derecha.append(["Pasivo Corriente"])
    for it in esf["pasivo"]["corriente"]:
        filas_derecha.append([it["nombre_cuenta"], f"S/ {it['valor']:,.2f}"])
    filas_derecha.append(["Total Pasivo Corriente",
                          f"S/ {esf['pasivo']['total_corriente']:,.2f}"])
    filas_derecha.append(["Pasivo No Corriente"])
    for it in esf["pasivo"]["no_corriente"]:
        filas_derecha.append([it["nombre_cuenta"], f"S/ {it['valor']:,.2f}"])
    filas_derecha.append(["Total Pasivo No Corriente",
                          f"S/ {esf['pasivo']['total_no_corriente']:,.2f}"])

    # Tabla activo
    encabs_a = ["Cuenta Activo", "S/"]
    fil_a = [[it["nombre_cuenta"], f"S/ {it['valor']:,.2f}"]
             for it in esf["activo"]["corriente"] + esf["activo"]["no_corriente"]]
    fil_a.append(["TOTAL ACTIVO", f"S/ {esf['activo']['total_activo']:,.2f}"])

    encabs_p = ["Cuenta Pasivo / Patrimonio", "S/"]
    fil_p = [[it["nombre_cuenta"], f"S/ {it['valor']:,.2f}"]
             for it in (esf["pasivo"]["corriente"]
                        + esf["pasivo"]["no_corriente"]
                        + esf["patrimonio"]["detalle"])]
    fil_p.append(["Resultado del Ejercicio",
                  f"S/ {esf['patrimonio']['resultado_ejercicio']:,.2f}"])
    fil_p.append(["TOTAL PASIVO + PATRIMONIO",
                  f"S/ {esf['total_pasivo_patrimonio']:,.2f}"])

    elementos.append(Paragraph("ACTIVO", _sub_style))
    elementos.append(_pdf_tabla(fil_a, encabs_a, col_widths=[10*cm, 4*cm]))
    elementos.append(Spacer(1, 0.3*cm))
    elementos.append(Paragraph("PASIVO Y PATRIMONIO", _sub_style))
    elementos.append(_pdf_tabla(fil_p, encabs_p, col_widths=[10*cm, 4*cm]))
    return elementos


def _pdf_estado_resultados() -> list:
    er = obtener_estado_resultados()
    elementos = [
        Paragraph(
            f"ESTADO DE RESULTADOS  ·  {er['periodo']['fecha_inicio']} al {er['periodo']['fecha_fin']}",
            _title_style
        ),
        Spacer(1, 0.3*cm)
    ]

    filas = [
        ["Ventas Netas / Ingresos por Servicios",
         f"S/ {er['ingresos']['ventas_netas']:,.2f}"],
        ["(-) Costo de Ventas",
         f"S/ {er['costo_ventas']['monto']:,.2f}"],
        ["UTILIDAD BRUTA",
         f"S/ {er['utilidad_bruta']:,.2f}"],
        ["(-) Gastos de Ventas",
         f"S/ {er['gastos_operativos']['gastos_ventas']['monto']:,.2f}"],
        ["(-) Gastos de Administración",
         f"S/ {er['gastos_operativos']['gastos_administracion']['monto']:,.2f}"],
        ["UTILIDAD OPERATIVA",
         f"S/ {er['utilidad_operativa']:,.2f}"],
        ["(+) Otros Ingresos",
         f"S/ {er['otros']['otros_ingresos']:,.2f}"],
        ["(-) Gastos Financieros",
         f"S/ {er['otros']['gastos_financieros']:,.2f}"],
        ["(+) Ingresos Financieros",
         f"S/ {er['otros']['ingresos_financieros']:,.2f}"],
        ["UTILIDAD ANTES DE IMPUESTOS",
         f"S/ {er['utilidad_antes_impuestos']:,.2f}"],
        [f"(-) Impuesto a la Renta ({er['impuesto_renta']['tasa']*100:.1f}%)",
         f"S/ {er['impuesto_renta']['monto']:,.2f}"],
        [f"{er['resultado']} NETA DEL PERÍODO",
         f"S/ {er['utilidad_neta']:,.2f}"],
    ]

    elementos.append(_pdf_tabla(filas, ["Descripción", "Monto"],
                                col_widths=[12*cm, 5*cm]))
    return elementos


def exportar_pdf(tablas: list = None) -> bytes:
    """
    Genera un PDF en memoria con las tablas solicitadas.

    Parámetros:
        tablas : list de str → subconjunto a incluir.
                Valores: "diario", "mayor", "balance",
                         "situacion", "resultados"
                Si None → todas.

    Retorna: bytes del archivo .pdf
    """
    if tablas is None:
        tablas = ["diario", "mayor", "balance", "situacion", "resultados"]

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=landscape(A4),
        rightMargin=1.5*cm, leftMargin=1.5*cm,
        topMargin=1.5*cm, bottomMargin=1.5*cm
    )

    mapa = {
        "diario":     _pdf_libro_diario,
        "mayor":      _pdf_libro_mayor,
        "balance":    _pdf_balance_comprobacion,
        "situacion":  _pdf_esf,
        "resultados": _pdf_estado_resultados,
    }

    story = []
    for i, tabla in enumerate(tablas):
        if tabla in mapa:
            story.extend(mapa[tabla]())
            if i < len(tablas) - 1:
                story.append(PageBreak())

    doc.build(story)
    buf.seek(0)
    return buf.read()
