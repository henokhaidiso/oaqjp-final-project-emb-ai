
"""
Flask application for the Emotion Detection web interface.
"""

import requests
from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/")
def render_index_page():
    """Render the main Emotion Detection webpage."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Analyze the submitted text and return its detected emotions."""
    text_to_analyze = request.args.get("textToAnalyze", "").strip()

    if not text_to_analyze:
        return "Invalid input! Please provide text to analyze.", 400

    try:
        response = emotion_detector(text_to_analyze)

        if response is None:
            return "Invalid input! Please try again.", 400

        anger = response["anger"]
        disgust = response["disgust"]
        fear = response["fear"]
        joy = response["joy"]
        sadness = response["sadness"]
        dominant_emotion = response["dominant_emotion"]

        return (
            "For the given statement, the system response is "
            f"'anger': {anger}, 'disgust': {disgust}, "
            f"'fear': {fear}, 'joy': {joy}, "
            f"'sadness': {sadness}. "
            f"The dominant emotion is {dominant_emotion}."
        )

    except requests.exceptions.RequestException:
        return "The emotion analysis service is currently unavailable. Please try again later.", 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
