# ============================================================
# interpretador.py
# Sistema Contable - Interpretación de Texto con IA (Gemini)
# ============================================================

import os
import json
import re
from google import genai
from dotenv import load_dotenv
from plan_cuentas import PLAN_CUENTAS, ALIAS_CUENTAS

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
cliente_ai = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """Eres un experto contador peruano especializado en contabilidad empresarial.
Tu tarea es analizar textos de enunciados contables y extraer TODOS los asientos contables
con sus respectivas cuentas, montos y clasificación Debe/Haber.

REGLAS CONTABLES FUNDAMENTALES:
- Todo asiento debe cuadrar: suma DEBE = suma HABER
- Activos aumentan en DEBE, disminuyen en HABER
- Pasivos y Patrimonio aumentan en HABER, disminuyen en DEBE
- Ingresos van en HABER, Gastos van en DEBE
- Caja/Banco → DEBE cuando se recibe dinero, HABER cuando se paga

Responde ÚNICAMENTE con un JSON válido, sin texto adicional, sin markdown.

FORMATO JSON:
{
  "asientos": [
    {
      "fecha": "YYYY-MM-DD",
      "glosa": "Descripción breve",
      "tipo_transaccion": "COMPRA|VENTA|PAGO|COBRO|APORTE|GASTO|OTRO",
      "subtipo": "MERCADERIA|SERVICIO|CAPITAL|etc",
      "metodo_pago": "CONTADO|CREDITO",
      "partidas": [
        {
          "codigo_cuenta": 101,
          "nombre_cuenta": "Caja",
          "tipo_movimiento": "D",
          "monto": 1000.00
        }
      ]
    }
  ]
}"""


def interpretar_texto(texto: str) -> dict:
    if not texto or not texto.strip():
        return {"error": "El texto recibido está vacío.", "asientos": []}

    try:
        prompt_completo = f"{SYSTEM_PROMPT}\n\nENUNCIADO A ANALIZAR:\n{texto}"

        respuesta = cliente_ai.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt_completo
        )

        contenido = respuesta.text.strip()
        contenido = re.sub(r"```json\s*", "", contenido)
        contenido = re.sub(r"```\s*", "", contenido)

        resultado = json.loads(contenido)

        if "asientos" not in resultado:
            return {"error": "Gemini no retornó el formato esperado.", "asientos": []}

        resultado = _validar_y_corregir(resultado)
        return resultado

    except json.JSONDecodeError as e:
        return {"error": f"Error al parsear JSON de Gemini: {e}", "asientos": []}
    except Exception as e:
        return {"error": f"Error en interpretador: {e}", "asientos": []}


def _validar_y_corregir(resultado: dict) -> dict:
    asientos_validados = []

    for asiento in resultado.get("asientos", []):
        total_debe = sum(
            p["monto"] for p in asiento.get("partidas", [])
            if p.get("tipo_movimiento") == "D"
        )
        total_haber = sum(
            p["monto"] for p in asiento.get("partidas", [])
            if p.get("tipo_movimiento") == "H"
        )

        asiento["total_debe"]  = round(total_debe, 2)
        asiento["total_haber"] = round(total_haber, 2)
        asiento["cuadrado"]    = round(total_debe, 2) == round(total_haber, 2)

        if not asiento["cuadrado"]:
            asiento["advertencia"] = (
                f"Asiento descuadrado: DEBE={total_debe:.2f} / HABER={total_haber:.2f}"
            )

        asientos_validados.append(asiento)

    resultado["asientos"]       = asientos_validados
    resultado["total_asientos"] = len(asientos_validados)
    return resultado