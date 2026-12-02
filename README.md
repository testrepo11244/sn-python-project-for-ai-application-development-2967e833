# Final project

## Emotion Detection Application

This repository, `oaqjp-final-project-emb-ai`, contains the final project for the
IBM Skills Network course **Build & Deploy AI Applications with Python & Flask**.

The application uses the Watson NLP Library to analyze a piece of text and detect
the emotions expressed in it. For a given statement, the application returns a
score for each of the five emotions — anger, disgust, fear, joy and sadness —
along with the dominant emotion of the statement.

## Project structure

| Path | Description |
|------|-------------|
| `EmotionDetection/__init__.py` | Package initializer; imports the application module |
| `EmotionDetection/emotion_detection.py` | Core `emotion_detector()` function that calls the Watson NLP service |
| `test/test_emotion_detection.py` | Unit tests for the emotion detection function |
| `server.py` | Flask web server that deploys the application |
| `templates/index.html` | Web UI for the application |
| `static/mywebscript.js` | Client-side script that calls the Flask server |
| `requirements.txt` | Python dependencies |

## How to run

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the unit tests:

   ```bash
   python -m unittest discover -s test
   ```

3. Start the Flask server:

   ```bash
   python server.py
   ```

4. Open `http://localhost:5000` in a browser, enter the text to analyze, and
   click **Run Emotion Detection**.