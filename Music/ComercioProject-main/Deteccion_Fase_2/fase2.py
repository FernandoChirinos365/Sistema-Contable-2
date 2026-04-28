import os
import json
import requests
from google.cloud import vision
from google.api_core.exceptions import GoogleAPIError
import time
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ImageAnalyzer:
    def __init__(self, google_credentials_path=None):
        """
        Inicializa el cliente de Google Vision API
        """
        self.client = None
        self.setup_google_vision(google_credentials_path)
        
    def setup_google_vision(self, credentials_path):
        """Configura el cliente de Google Vision"""
        try:
            if credentials_path and os.path.exists(credentials_path):
                os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
                self.client = vision.ImageAnnotatorClient()
                logger.info("Google Vision API configurada correctamente")
            else:
                logger.warning("No se encontraron credenciales de Google Vision")
        except Exception as e:
            logger.error(f"Error configurando Google Vision: {e}")

    def analyze_image(self, image_path):
        """
        Analiza una imagen usando Google Vision API
        """
        if not self.client:
            return {"error": "Google Vision API no configurada"}
        
        try:
            # Cargar imagen
            with open(image_path, 'rb') as image_file:
                content = image_file.read()
            
            image = vision.Image(content=content)
            
            # Realizar múltiples detecciones
            responses = {
                "label_detection": self.client.label_detection(image=image),
                "web_detection": self.client.web_detection(image=image),
                "safe_search": self.client.safe_search_detection(image=image),
                "text_detection": self.client.text_detection(image=image),
            }
            
            return self._process_vision_responses(responses, image_path)
            
        except GoogleAPIError as e:
            logger.error(f"Error de Google Vision API: {e}")
            return {"error": f"Error de API: {e}"}
        except Exception as e:
            logger.error(f"Error analizando imagen: {e}")
            return {"error": f"Error procesando imagen: {e}"}

    def _process_vision_responses(self, responses, image_path):
        """Procesa las respuestas de Vision API"""
        result = {
            "image_path": image_path,
            "analysis_timestamp": time.time(),
            "labels": [],
            "web_entities": [],
            "matching_images": [],
            "similar_images": [],
            "detected_text": "",
            "safe_search": {},
            "fake_indicators": []
        }
        
        # Procesar etiquetas
        if responses["label_detection"].label_annotations:
            result["labels"] = [
                {
                    "description": label.description,
                    "score": label.score,
                    "topicality": label.topicality
                }
                for label in responses["label_detection"].label_annotations
            ]
        
        # Procesar detección web
        if responses["web_detection"].web_detection:
            web_detection = responses["web_detection"].web_detection
            
            # Entidades web
            if web_detection.web_entities:
                result["web_entities"] = [
                    {
                        "description": entity.description,
                        "score": entity.score
                    }
                    for entity in web_detection.web_entities
                ]
            
            # Imágenes coincidentes
            if web_detection.full_matching_images:
                result["matching_images"] = [
                    {"url": img.url} for img in web_detection.full_matching_images
                ]
            
            # Imágenes similares
            if web_detection.visually_similar_images:
                result["similar_images"] = [
                    {"url": img.url} for img in web_detection.visually_similar_images
                ]
        
        # Procesar texto detectado
        if responses["text_detection"].text_annotations:
            result["detected_text"] = responses["text_detection"].text_annotations[0].description
        
        # Procesar safe search
        if responses["safe_search"]:
            safe_search = responses["safe_search"].safe_search_annotation
            result["safe_search"] = {
                "adult": safe_search.adult.name,
                "spoof": safe_search.spoof.name,
                "medical": safe_search.medical.name,
                "violence": safe_search.violence.name,
                "racy": safe_search.racy.name
            }
        
        # Analizar indicadores de fake
        result["fake_indicators"] = self._analyze_fake_indicators(result)
        
        return result

    def _analyze_fake_indicators(self, analysis_result):
        """Analiza indicadores de imagen potencialmente falsa"""
        indicators = []
        
        # Indicador 1: Múltiples imágenes coincidentes (posible reutilización)
        if len(analysis_result["matching_images"]) > 3:
            indicators.append({
                "type": "multiple_matches",
                "description": f"Imagen encontrada en {len(analysis_result['matching_images'])} sitios web diferentes",
                "risk_level": "medium"
            })
        
        # Indicador 2: Texto detectado que podría ser manipulado
        detected_text = analysis_result["detected_text"]
        if detected_text:
            fake_keywords = ["fake", "falso", "manipulado", "editado", "photoshop"]
            if any(keyword in detected_text.lower() for keyword in fake_keywords):
                indicators.append({
                    "type": "suspicious_text",
                    "description": "Texto en imagen sugiere manipulación",
                    "risk_level": "high"
                })
        
        # Indicador 3: Contenido inapropiado según safe search
        safe_search = analysis_result["safe_search"]
        if safe_search.get("spoof") in ["POSSIBLE", "LIKELY"]:
            indicators.append({
                "type": "possible_spoof",
                "description": "Google detecta posible contenido engañoso",
                "risk_level": "medium"
            })
        
        return indicators

    def generate_verification_report(self, image_path):
        """
        Genera un reporte completo de verificación de imagen
        """
        logger.info(f"Analizando imagen: {image_path}")
        
        # Análisis con Vision API
        vision_analysis = self.analyze_image(image_path)
        
        # Consolidar reporte
        report = {
            "image_analysis": vision_analysis,
            "verification_summary": self._generate_summary(vision_analysis),
            "timestamp": time.time()
        }
        
        return report

    def _generate_summary(self, vision_analysis):
        """Genera un resumen de verificación"""
        summary = {
            "confidence": "unknown",
            "recommendation": "Verificar manualmente",
            "key_findings": []
        }
        
        # Analizar indicadores de fake
        fake_indicators = vision_analysis.get("fake_indicators", [])
        if fake_indicators:
            high_risk = any(indicator["risk_level"] == "high" for indicator in fake_indicators)
            summary["confidence"] = "low" if high_risk else "medium"
            summary["recommendation"] = "Posible contenido falso - Verificar cuidadosamente"
            summary["key_findings"].extend([
                f"Indicador: {indicator['description']}" 
                for indicator in fake_indicators
            ])
        else:
            summary["confidence"] = "high"
            summary["recommendation"] = "Contenido parece legítimo"
        
        return summary

# Funciones de utilidad para usar en el proyecto principal
def analyze_single_image(image_path, credentials_path=None):
    """Función simple para análisis de una sola imagen"""
    analyzer = ImageAnalyzer(credentials_path)
    return analyzer.generate_verification_report(image_path)

def batch_analyze_images(image_folder, credentials_path=None):
    """Analiza múltiples imágenes en un directorio"""
    analyzer = ImageAnalyzer(credentials_path)
    results = {}
    
    for filename in os.listdir(image_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
            image_path = os.path.join(image_folder, filename)
            results[filename] = analyzer.generate_verification_report(image_path)
    
    return results

# Ejemplo de uso
if __name__ == "__main__":
    print("✅ Clase ImageAnalyzer cargada correctamente")