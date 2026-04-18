from gtts import gTTS
import os
import io
import streamlit as st

def text_to_voice(text, lang='en'):
    tts = gTTS(text=text, lang=lang,slow=False)
    audio_data = io.BytesIO()
    tts.write_to_fp(audio_data)
    audio_data.seek(0)
    return audio_data

# st.title("Text to Voice Converter")
# input_text = st.text_area("Enter text to convert to voice:", height=200)
# if st.button("Convert to Voice"):
#     if input_text.strip() == "":
#         st.warning("Please enter some text to convert.")
#     else:
#         audio_data = text_to_voice(input_text)
#         st.audio(audio_data, format='audio/mp3')