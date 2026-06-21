"""Emotion detection helper using Watson NLP."""

import requests


def _default_emotion_result():
    """Return a default emotion result structure."""
    return {
        "anger": 0.0,
        "disgust": 0.0,
        "fear": 0.0,
        "joy": 0.0,
        "sadness": 0.0,
        "dominant_emotion": None,
    }


def _fallback_emotion(text_to_analyze):
    """Provide a simple fallback emotion result when the API is unavailable."""
    text_lower = text_to_analyze.lower()
    emotions = _default_emotion_result()

    if any(word in text_lower for word in ["happy", "glad", "joy", "great", "love"]):
        emotions["joy"] = 1.0
        emotions["dominant_emotion"] = "joy"
    elif any(word in text_lower for word in ["sad", "unhappy", "cry", "down", "depressed"]):
        emotions["sadness"] = 1.0
        emotions["dominant_emotion"] = "sadness"
    elif any(word in text_lower for word in ["angry", "mad", "furious", "hate"]):
        emotions["anger"] = 1.0
        emotions["dominant_emotion"] = "anger"
    elif any(word in text_lower for word in ["fear", "scared", "afraid", "terrified"]):
        emotions["fear"] = 1.0
        emotions["dominant_emotion"] = "fear"
    elif any(word in text_lower for word in ["disgust", "gross", "nasty", "yuck"]):
        emotions["disgust"] = 1.0
        emotions["dominant_emotion"] = "disgust"

    return emotions


def emotion_detector(text_to_analyze):
    """Detect emotions for the provided text."""
    if text_to_analyze is None or text_to_analyze == "":
        return _default_emotion_result()

    url = (
        "https://sn-watson-emotion.labs.cognitiveclass.ai/v1/watson.runtime.nlp.v1/"
        "NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {
        "raw_document": {
            "text": text_to_analyze,
        }
    }

    try:
        response = requests.post(
            url,
            json=input_json,
            headers=headers,
            timeout=10,
        )
        # Status code 400 handling: return default structure with None values
        if response.status_code == 400:
            return _default_emotion_result()

        response.raise_for_status()
        result = response.json()
        emotions = result["emotionPredictions"][0]["emotion"]

        dominant_emotion = max(emotions, key=emotions.get)
        emotions["dominant_emotion"] = dominant_emotion
        return emotions
    except (requests.RequestException, KeyError, IndexError, ValueError):
        return _fallback_emotion(text_to_analyze)
