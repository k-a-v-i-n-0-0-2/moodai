import streamlit as st
import cv2
import numpy as np
from deepface import DeepFace
from spotify import MusicRecommender
import time

# Initialize components
detector = DeepFace
recommender = MusicRecommender()

# Streamlit UI Configuration
st.set_page_config(page_title="MoodBeats AI", layout="wide")
st.title("🎵 MoodBeats AI - Multi-Language Music Recommender")

# Session State
if 'history' not in st.session_state:
    st.session_state.history = []

# Webcam and Processing
col1, col2 = st.columns([1, 1])

with col1:
    st.header("Live Emotion Detection")
    run = st.checkbox('Start Webcam')
    frame_placeholder = st.empty()
    emotion_placeholder = st.empty()

with col2:
    st.header("Music Recommendations")
    recommendations_placeholder = st.empty()

if run:
    cap = cv2.VideoCapture(0)
    last_emotion = None
    
    while run:
        ret, frame = cap.read()
        if not ret:
            st.error("Webcam error - try changing camera index (0 → 1)")
            break
        
        # Display webcam feed
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(frame_rgb)
        
        # Process every 5 seconds
        if time.time() % 5 < 0.1:
            try:
                # Emotion detection (7 emotions)
                result = DeepFace.analyze(
                    img_path=frame_rgb,
                    actions=['emotion'],
                    enforce_detection=False,
                    silent=True
                )
                last_emotion = result[0]['dominant_emotion']
                emotion_placeholder.success(f"Current Mood: {last_emotion.capitalize()}")
                
                # Update recommendations
                if last_emotion:
                    all_recommendations = recommender.get_recommendations(last_emotion)
                    
                    # Build the recommendations display
                    with recommendations_placeholder.container():
                        for language, songs in all_recommendations.items():
                            if songs:  # Only show language if songs exist
                                with st.expander(f"🌍 {language} Songs", expanded=(language=="English")):
                                    for song in songs:
                                        col1, col2 = st.columns([4, 1])
                                        with col1:
                                            st.markdown(f"**{song['name']}**")
                                        with col2:
                                            st.markdown(
                                                f'<a href="{song["url"]}" target="_blank" style="text-decoration: none;">'
                                                f'<button style="background-color:#1DB954;color:white;border:none;padding:5px 10px;border-radius:5px;">'
                                                f'▶ Play</button></a>',
                                                unsafe_allow_html=True
                                            )
                                    
                    # Save to history
                    st.session_state.history.append({
                        'time': time.strftime("%H:%M:%S"),
                        'mood': last_emotion,
                        'songs': [f"{lang}: {s['name']}" for lang, songs in all_recommendations.items() for s in songs]
                    })
                
            except Exception as e:
                st.warning(f"Processing error: {e}")
    
    cap.release()

# History Section
st.subheader("🎶 Recent Recommendations")
for entry in st.session_state.history[-3:]:
    st.write(f"⏰ {entry['time']} - {entry['mood'].capitalize()}:")
    for song in entry['songs'][:3]:  # Show first 3 songs
        st.write(f"• {song}")
    st.write("---")