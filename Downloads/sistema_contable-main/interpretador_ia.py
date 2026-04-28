# ============================================================
# interpretador_ia.py
# Envía el texto extraído a Gemini y recibe los asientos
# contables estructurados en formato JSON
# ============================================================

from google import genai
from dotenv import load_dotenv
import os
import json
import re

# Cargar la API key desde el archivo .env
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise EnvironmentError(
        "No se encontró GEMINI_API_KEY en el archivo .env. "
        "Verifica que el archivo .env existe y contiene la key."
    )

cliente = genai.Client(api_key=GEMINI_API_KEY)


# ------------------------------------------------------------
# PROMPT BASE PARA GEMINI
# ------------------------------------------------------------

PROMPT_SISTEMA = """
Eres un contador experto en el sistema contable peruano.
Tu tarea es analizar el texto que te proporcionaré y convertirlo 
en asientos contables estructurados.

El plan de cuentas que debes usar es el siguiente:
- 10: Caja (Efectivo) → ACTIVO
- 12: Cuentas x Cobrar Comercial → ACTIVO
- 20: Inventarios → ACTIVO
- 33: Activo Fijo → ACTIVO
- 39: Depreciación Acumulada → ACTIVO
- 41: Remuneraciones por Pagar → PASIVO
- 42: Cuentas x Pagar Comercial → PASIVO
- 50: Patrimonio (Capital Social) → CAPITAL
- 70: Ingresos (Ventas) → CAPITAL
- 75: Otros Ingresos → CAPITAL
- 62: Gastos de Personal → CAPITAL
- 63: Gastos de Servicios Prestados por Terceros → CAPITAL
- 66: Pérdidas de Activo → CAPITAL
- 68: Gastos de Depreciación → CAPITAL
- 69: Costo de Ventas → CAPITAL

Tipos de transacción válidos:
- TIPO: APORTE, COMPRA, INGRESO, DEVOLUCION, PERDIDA, PAGO, DEPRECIACION
- SUBTIPO: CAPITAL, MERCADERIA, SERVICIO, ACTIVO_FIJO, VENTA, DONACION, FACTURA, PERSONAL, SERVICIOS_DE_TERCEROS

Métodos de pago:
- 1: CONTADO
- 2: CREDITO

REGLAS CONTABLES:
1. Todo asiento debe cuadrar: suma del DEBE = suma del HABER
2. En ventas al crédito: DEBE va a cuenta 12, HABER a cuenta 70
3. En ventas al contado: DEBE va a cuenta 10, HABER a cuenta 70
4. En compras al contado: DEBE a cuenta 20, HABER a cuenta 10
5. En compras al crédito: DEBE a cuenta 20, HABER a cuenta 42
6. Aporte de socios: DEBE a cuenta 10, HABER a cuenta 50
7. Costo de ventas siempre acompaña a una venta: DEBE a cuenta 69, HABER a cuenta 20

Devuelve ÚNICAMENTE un JSON válido con esta estructura exacta,
sin texto adicional, sin explicaciones, sin bloques de código markdown:

{
  "asientos": [
    {
      "fecha": "DD/MM/AAAA",
      "glosa": "descripción del asiento",
      "tipo_transaccion": "TIPO",
      "sub_tipo_transaccion": "SUBTIPO",
      "metodo_pago": 1,
      "partidas": [
        {
          "cod_cuenta": 10,
          "tipo_movimiento": "D",
          "monto": 1000.00
        },
        {
          "cod_cuenta": 50,
          "tipo_movimiento": "H",
          "monto": 1000.00
        }
      ]
    }
  ]
}
"""


# ------------------------------------------------------------
# FUNCIÓN PRINCIPAL
# ------------------------------------------------------------

def interpretar_texto(texto_extraido: str) -> list:
    """
    Envía el texto extraído de cualquier archivo a Gemini
    y recibe los asientos contables en formato JSON.

    Parámetros:
        texto_extraido : str → texto extraído por cualquier lector

    Retorna:
        list → lista de asientos contables listos para procesar
    """
    if not texto_extraido or not texto_extraido.strip():
        raise ValueError("El texto extraído está vacío. No hay nada que interpretar.")

    prompt_completo = f"{PROMPT_SISTEMA}\n\nTEXTO A ANALIZAR:\n{texto_extraido}"

    try:
        print("[INFO] Enviando texto a Gemini para interpretación...")

        respuesta = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt_completo
        )
        texto_respuesta = respuesta.text.strip()

        # Limpiar posibles bloques markdown que Gemini a veces agrega
        texto_respuesta = re.sub(r'```json\s*', '', texto_respuesta)
        texto_respuesta = re.sub(r'```\s*', '', texto_respuesta)
        texto_respuesta = texto_respuesta.strip()

        # Parsear el JSON
        datos = json.loads(texto_respuesta)
        asientos = datos.get("asientos", [])

        if not asientos:
            raise ValueError("Gemini no detectó asientos contables en el texto.")

        print(f"[OK] Gemini interpretó {len(asientos)} asiento(s) contable(s).")
        return asientos

    except json.JSONDecodeError as e:
        print(f"[ERROR] La respuesta de Gemini no es JSON válido: {e}")
        print(f"Respuesta recibida:\n{texto_respuesta}")
        raise RuntimeError(
            "Gemini devolvió una respuesta en formato incorrecto. "
            "Intenta de nuevo o verifica el texto de entrada."
        )
    except Exception as e:
        raise RuntimeError(f"Error al comunicarse con Gemini: {e}")


def validar_asientos(asientos: list) -> list:
    """
    Valida que cada asiento cuadre (Debe == Haber).
    Marca los asientos descuadrados con una advertencia
    pero no los descarta — el motor contable los registra
    con estado DESCUADRADO para revisión manual.

    Retorna la lista de asientos con un campo 'estado' agregado.
    """
    asientos_validados = []

    for i, asiento in enumerate(asientos, start=1):
        total_debe  = sum(p['monto'] for p in asiento['partidas'] if p['tipo_movimiento'] == 'D')
        total_haber = sum(p['monto'] for p in asiento['partidas'] if p['tipo_movimiento'] == 'H')

        if round(total_debe, 2) == round(total_haber, 2):
            asiento['estado'] = 'CUADRADO'
        else:
            asiento['estado'] = 'DESCUADRADO'
            print(
                f"[ADVERTENCIA] Asiento #{i} ('{asiento.get('glosa', '')}') "
                f"descuadrado → Debe: {total_debe:.2f} | Haber: {total_haber:.2f}"
            )

        asientos_validados.append(asiento)

    cuadrados    = sum(1 for a in asientos_validados if a['estado'] == 'CUADRADO')
    descuadrados = sum(1 for a in asientos_validados if a['estado'] == 'DESCUADRADO')
    print(f"[INFO] Validación: {cuadrados} cuadrado(s), {descuadrados} descuadrado(s).")

    return asientos_validados


# ------------------------------------------------------------
# Prueba directa
# ------------------------------------------------------------

if __name__ == "__main__":
    texto_prueba = """
    La Cia ABC inicia sus operaciones el 01/04/09.
    Los socios aportan en total S/. 10,000 en efectivo.
    El 02/04/09 se adquirieron gaseosas por S/. 4,000 al contado.
    El 15/05/09 se realizó una venta por S/. 6,000 al contado.
    """

    try:
        asientos = interpretar_texto(texto_prueba)
        asientos = validar_asientos(asientos)
        print("\n--- ASIENTOS INTERPRETADOS ---")
        print(json.dumps(asientos, indent=2, ensure_ascii=False))
    except Exception as e:
        print(f"[ERROR] {e}")