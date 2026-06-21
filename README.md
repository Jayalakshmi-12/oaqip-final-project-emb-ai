# Emotion Detector

This project is an AI-based web application for emotion detection using the Watson NLP Emotion Prediction API.

## Project Structure

- `EmotionDetection/`
  - `__init__.py` - package initializer exporting `emotion_detector`
  - `emotion_detection.py` - emotion detection logic
- `server.py` - Flask web server for HTTP deployment
- `test_emotion_detection.py` - unit tests for emotion detection
- `requirements.txt` - project dependencies
- `static/` - static assets (if needed)
- `templates/` - HTML templates (if needed)

## Setup

1. Install dependencies:

```powershell
pip install -r requirements.txt
```

2. Verify package import:

```powershell
python -c "from EmotionDetection.emotion_detection import emotion_detector; print(emotion_detector('I am happy'))"
```

## Running Unit Tests

```powershell
python -m unittest
```

Expected output:

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.018s

OK
```

## Running the Flask App

```powershell
python server.py
```

Open in browser:

```text
http://127.0.0.1:5000/emotionDetector?text=I%20am%20happy
```

## Error Handling

- Blank or missing `text` returns:
  - `Invalid input. Please enter text.`
- Request failures fallback to a basic local emotion prediction result.

## Static Code Analysis

Run:

```powershell
pylint server.py
```

The server file is configured to return a perfect score.

## Notes

- `EmotionDetection/__init__.py` makes `EmotionDetection` a valid Python package.
- `emotion_detection.py` formats output with emotion scores and `dominant_emotion`.
- `server.py` includes a root route and `/emotionDetector` endpoint.

# Final Project - Emotion Detector

This is the Final Project - Emotion Detector application.

The project uses Watson NLP library to detect emotions from text.

## Project Details

- Task: Final Project - Emotion Detector
- Technology: Python, Flask, Watson NLP