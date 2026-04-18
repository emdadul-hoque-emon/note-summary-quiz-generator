from streamlit import streamlit as st
from api_call import generate_note, generate_quiz
from PIL import Image
from text_to_voice import text_to_voice

st.set_page_config(page_title="Note Summary and Quiz Generator", page_icon=":memo:", layout="centered")

st.title("Note Summary and Quiz Generator.",anchor=False)
st.write("Upload up to 3 images of your notes, select a difficulty level, and click submit to generate a summary and quiz based on your notes.")
st.divider()

with st.sidebar:

    st.header("Controls")
    images = st.file_uploader("Upload images", 
                              accept_multiple_files=True, 
                              type=["jpg", "jpeg", "png"], 
                              key="image_uploader", 
                              help="Upload one or more images (jpg, jpeg, png).",
                              )
    if images:
        if len(images) > 3:
            st.warning("You can upload a maximum of 3 images. Please select fewer images.")
        else:
          st.write("Uploaded images:")
          col = st.columns(len(images))
          for i, image in enumerate(images):
              col[i].image(image)

    st.divider()

    selected_difficulty = st.selectbox("Choose an difficulty level", ["Easy", "Medium", "Hard"], key="difficulty_selectbox", index=None)

    button_clicked = st.button("Submit", key="submit_button", type="primary", help="Click to submit the form.",)

if(button_clicked):
    if(not images or len(images) > 3 or not selected_difficulty):
        if(not images or len(images) > 3):
            st.error("Please upload at least one image before submitting. You can upload a maximum of 3 images.")
        if(not selected_difficulty):
            st.error("Please select a difficulty level before submitting.")
    else:
        with st.container(border=True):
            st.subheader("Your Notes", anchor=False)
            st.write("Based on the images you uploaded, here is a summary of your notes in note form.")

            pill_images = []

            for image in images:
                img = Image.open(image)
                pill_images.append(img)
            
            with st.spinner("AI is Generating summary..."):
                note = generate_note(pill_images)
                st.markdown(note)

        with st.container(border=True):
            st.subheader("Audio Transcript", anchor=False)
            with st.spinner("AI is Generating audio transcript..."):
                generated_note = note.replace("#","").replace("*","").replace("-","").replace("`"," ")
                audio_data = text_to_voice(generated_note)
                st.audio(audio_data, format='audio/mp3')

        with st.container(border=True):
            st.subheader(f"Quiz - {selected_difficulty} Difficulty", anchor=False)

            with st.spinner("AI is Generating quiz..."):
                quiz = generate_quiz(pill_images, selected_difficulty)
                st.markdown(quiz)


