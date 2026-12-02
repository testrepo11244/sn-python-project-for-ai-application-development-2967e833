"""
EmotionDetection package initializer.

Imports the application module so that the emotion detection function can be
used directly from the package, for example:

    from EmotionDetection import emotion_detector
"""

from .emotion_detection import emotion_detector

__all__ = ["emotion_detector"]