"""Flask server for the Emotion Detector application."""

from flask import Flask, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/")
def index():
    """Return a simple homepage explaining the emotion detector route."""
    return (
        "Emotion Detector is running. Use /emotionDetector?text=YOUR_TEXT "
        "to get emotion predictions."
    )


@app.route("/emotionDetector")
def emotion_detection():
    """Handle emotion detection requests from the query string."""
    text = request.args.get("text")

    if text is None or text == "":
        return "Invalid input. Please enter text."

    result = emotion_detector(text)

    return str(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
