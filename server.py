import replicate
import logging

logger = logging.getLogger(__name__)

def generate_video_segment(prompt_text):
    """
    Generuje wideo za pomocą modelu alibaba/happyhorse-1.0 na platformie Replicate.
    Zwraca bezpośredni URL do pliku .mp4.
    """
    logger.info("🎬 Rozpoczynam generowanie wideo przez Replicate (HappyHorse)...")
    
    try:
        # Przygotowanie danych wejściowych
        input_data = {
            "prompt": prompt_text
        }
        
        # Wywołanie API
        output = replicate.run(
            "alibaba/happyhorse-1.0",
            input=input_data
        )
        
        # Bezpieczne wyciągnięcie adresu URL wideo
        if output and hasattr(output, 'url'):
            video_url = output.url
        elif isinstance(output, str) and output.startswith("http"):
            video_url = output
        else:
             video_url = str(output)
             
        logger.info(f"✅ Wideo wygenerowane pomyślnie. URL: {video_url}")
        return video_url

    except Exception as e:
        logger.error(f"❌ Krytyczny błąd Replicate API: {e}")
        return None
