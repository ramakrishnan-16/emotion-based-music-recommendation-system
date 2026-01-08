=========================================
Emotion-Based Music Recommendation System
=========================================

Developed by : Ramakrishnan J
Year         : 2025
Technologies : Python, NLP (Transformers / Emotion Classification),
               Streamlit, PyTorch, Machine Learning,
               yt-dlp, YouTube Integration
Project Type : Emotion Analysis & Music Recommendation System

---------------------------------------------------------
ABOUT THE PROJECT
---------------------------------------------------------

The Emotion-Based Music Recommendation System analyzes a user’s
emotional state from text input using Natural Language Processing (NLP)
and recommends suitable music in real time.

By understanding emotions such as joy, sadness, calm, motivation,
devotional, party, and more, the system delivers personalized
YouTube-based music suggestions that match the user’s mood and
preferred language.

---------------------------------------------------------
CORE HIGHLIGHTS
---------------------------------------------------------

* Emotion detection using NLP-based classification models
* Support for both automatic emotion detection and manual mood selection
* Intelligent keyword-based fallback mechanism
* Multi-language music recommendations
* Real-time YouTube music playback
* Emotion-to-genre mapping for accurate suggestions
* Interactive and user-friendly Streamlit interface
* Lightweight and fast recommendation workflow

---------------------------------------------------------
SUPPORTED EMOTIONS & MOODS
---------------------------------------------------------

* Joy / Happy
* Sadness
* Anger
* Calm / Relax
* Motivation
* Devotional
* Love
* Party
* Neutral
* Surprise
* Fear
* Disgust

---------------------------------------------------------
HOW THE SYSTEM WORKS
---------------------------------------------------------

* User enters text describing their mood or selects a manual emotion
* System checks for keyword-based emotion hints
* If no keyword is detected, NLP model predicts the emotion
* Emotion confidence score is calculated
* Detected emotion is mapped to a suitable music genre
* YouTube search retrieves relevant music tracks
* Recommended tracks are displayed with instant playback

---------------------------------------------------------
TECHNOLOGIES USED
---------------------------------------------------------

Core:
* Python
* Streamlit
* Natural Language Processing (NLP)
* Machine Learning (Emotion Classification)

Libraries & Tools:
* Transformers
* PyTorch
* yt-dlp
* YouTube Search Integration

---------------------------------------------------------
REQUIRED LIBRARIES
---------------------------------------------------------

pip install streamlit torch transformers yt-dlp

---------------------------------------------------------
TO RUN THE PROJECT
---------------------------------------------------------

streamlit run app.py

---------------------------------------------------------
NOTES
---------------------------------------------------------

* Emotion predictions are probabilistic and confidence-based
* Keyword fallback improves reliability for short inputs
* Music recommendations depend on YouTube search results
* Designed for learning, experimentation, and portfolio use
* Not affiliated with YouTube or any music streaming platform