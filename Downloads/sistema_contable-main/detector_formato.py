# ============================================================
# detector_formato.py
# Detecta automáticamente el tipo de archivo recibido
# y llama al lector correspondiente
# ============================================================

import os

# Extensiones reconocidas por tipo
EXTENSIONES = {
    'excel'  : ['.xlsx', '.xls'],
    'csv'    : ['.csv'],
    'pdf'    : ['.pdf'],
    'imagen' : ['.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.webp'],
    'audio'  : ['.mp3', '.wav', '.ogg', '.m4a', '.flac'],
}


def detectar_formato(ruta_archivo: str) -> str:
    """
    Recibe la ruta de un archivo y retorna su tipo como string.

    Retorna uno de: 'excel', 'csv', 'pdf', 'imagen', 'audio'
    Lanza ValueError si el formato no es reconocido.
    """
    if not os.path.exists(ruta_archivo):
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_archivo}")

    _, extension = os.path.splitext(ruta_archivo)
    extension = extension.lower()

    for tipo, extensiones in EXTENSIONES.items():
        if extension in extensiones:
            return tipo

    raise ValueError(
        f"Formato '{extension}' no reconocido. "
        f"Formatos soportados: Excel, CSV, PDF, imagen (PNG/JPG), audio (MP3/WAV)"
    )


def procesar_archivo(ruta_archivo: str) -> str:
    """
    Función principal del módulo.
    Detecta el formato y llama al lector correspondiente.
    Retorna el texto extraído del archivo, listo para enviar a Gemini.

    Parámetros:
        ruta_archivo : str → ruta completa al archivo subido
    """
    tipo = detectar_formato(ruta_archivo)
    print(f"[INFO] Archivo detectado como: {tipo.upper()} → {os.path.basename(ruta_archivo)}")

    if tipo == 'excel':
        from lectores.leer_excel import extraer_texto_excel
        return extraer_texto_excel(ruta_archivo)

    elif tipo == 'csv':
        from lectores.leer_csv import extraer_texto_csv
        return extraer_texto_csv(ruta_archivo)

    elif tipo == 'pdf':
        from lectores.leer_pdf import extraer_texto_pdf
        return extraer_texto_pdf(ruta_archivo)

    elif tipo == 'imagen':
        from lectores.leer_imagen import extraer_texto_imagen
        return extraer_texto_imagen(ruta_archivo)

    elif tipo == 'audio':
        from lectores.leer_voz import extraer_texto_voz
        return extraer_texto_voz(ruta_archivo)


# ------------------------------------------------------------
# Prueba directa
# ------------------------------------------------------------

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Uso: python detector_formato.py <ruta_del_archivo>")
        print("Ejemplo: python detector_formato.py diario.xlsx")
    else:
        ruta = sys.argv[1]
        try:
            texto = procesar_archivo(ruta)
            print("\n--- TEXTO EXTRAÍDO ---")
            print(texto)
        except (FileNotFoundError, ValueError) as e:
            print(f"[ERROR] {e}")