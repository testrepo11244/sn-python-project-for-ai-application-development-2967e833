# Final project

## Introduction

This repository contains the final project for the course **Build & Deploy AI Applications with Python & Flask**.

The project is an **Emotion Detection** application built using the Watson NLP Library. The application accepts a text statement as input, analyzes it with the Watson NLP emotion detection model, and returns the scores for five emotions — anger, disgust, fear, joy, and sadness — along with the dominant emotion detected in the text. The application is deployed as a web application using Flask.

## Project Structure

- `EmotionDetection/__init__.py` — Package initializer that imports the application module.
- `EmotionDetection/emotion_detection.py` — Contains the `emotion_detector` function that calls the Watson NLP library.
- `test_emotion_detection.py` — Unit tests for the `emotion_detector` function.
- `server.py` — Flask server that deploys the emotion detector as a web application.
- `templates/index.html` — HTML front end for the application.
- `static/mywebscript.js` — JavaScript used by the front end to call the Flask server.
- `screenshots/6b_deployment_test.png` — Screenshot of the deployed application.
- `screenshots/7c_error_handling_interface.png` — Screenshot of the error handling for blank input.

## Features

- Emotion detection using the Watson NLP Library
- Formatted output showing the score for each emotion and the dominant emotion
- Web deployment using Flask
- Error handling for blank input (status code 400)
- Unit tests using `unittest`
- Static code analysis with Pylint (10/10 score)

## How to Run the Application

1. Clone the repository:

    git clone https://github.com/<your-github-username>/oaqjp-final-project-emb-ai.git
    cd oaqjp-final-project-emb-ai

2. Install the required packages:

    pip install -r requirements.txt

3. Start the Flask server:

    python server.py

4. Open a browser and navigate to http://localhost:5000 to use the Emotion Detection application.

## Running the Unit Tests

    python test_emotion_detection.py

## Static Code Analysis

    pylint server.py