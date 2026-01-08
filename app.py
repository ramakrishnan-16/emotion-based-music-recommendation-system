import streamlit as st
from models.emotion_model import EmotionDetector
from utils.music_api import get_music_for_emotion

st.set_page_config(page_title="Emotion-Based Music Generator", page_icon="🎵")
st.title("Emotion-Based Music Recommendation (YouTube)")
st.write("Type your mood or feelings, select language, and get music recommendations!")

language_options = ["English", "Hindi", "Malayalam", "Tamil", "Other"]
language = st.selectbox("Select music language:", language_options)

mood_options = ["auto-detect"] + [
    "anger", "disgust", "fear", "joy", "neutral", "sadness", "surprise",
    "motivational", "devotional", "love", "calm", "party", "relax"
]
mood = st.selectbox("Select your mood (or auto-detect from text):", mood_options)

user_input = st.text_area("Describe your current mood or feelings:", "")

KEYWORD_EMOTION = {
    "motivational": "motivational",
    "devotional": "devotional",
    "love": "love",
    "happy": "joy",
    "sad": "sadness",
    "calm": "calm",
    "angry": "anger",
    "surprised": "surprise",
    "party": "party",
    "relax": "relax"
}

if st.button("Get Music"):
    if not user_input.strip() and mood == "auto-detect":
        st.warning("Please enter some text or select a mood!")
    else:

        if mood != "auto-detect":
            emotion = mood
            st.success(f"Selected mood: **{emotion}**")
        else:
            user_input_lower = user_input.lower()
            found_keyword = False
            for key in KEYWORD_EMOTION:
                if key in user_input_lower:
                    emotion = KEYWORD_EMOTION[key]
                    st.success(f"Detected keyword mood: **{emotion}**")
                    found_keyword = True
                    break

            if not found_keyword:
                detector = EmotionDetector()
                emotion, confidence = detector.predict_emotion(user_input)
                st.success(f"Detected emotion: **{emotion}** (confidence: {confidence:.2f})")

        music_list = get_music_for_emotion(emotion, language)
        st.subheader("🎵 Recommended Tracks:")

        for idx, track in enumerate(music_list, 1):
            st.write(f"{idx}. {track['name']} by {track['author']}")
            st.video(track['url'])