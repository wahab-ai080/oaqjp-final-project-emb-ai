"""
Emotion Detection module using Watson NLP library.
"""
import json
import requests


def emotion_detector(text_to_analyze):
    """
    Analyzes the emotions in the provided text using Watson NLP.
    Returns a dictionary with scores for anger, disgust, fear, joy, sadness,
    and the dominant emotion.
    """
    url = (
        'https://sn-watson-emotion.labs.skills.network'
        '/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    myobj = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=myobj, headers=headers, timeout=30)

    formatted_response = {
        'anger': None,
        'disgust': None,
        'fear': None,
        'joy': None,
        'sadness': None,
        'dominant_emotion': None
    }

    if response.status_code == 200:
        json_response = json.loads(response.text)
        emotions = json_response['emotionPredictions'][0]['emotion']
        
        formatted_response['anger'] = emotions['anger']
        formatted_response['disgust'] = emotions['disgust']
        formatted_response['fear'] = emotions['fear']
        formatted_response['joy'] = emotions['joy']
        formatted_response['sadness'] = emotions['sadness']
        
        dominant_emotion = max(emotions, key=emotions.get)
        formatted_response['dominant_emotion'] = dominant_emotion

    return formatted_response