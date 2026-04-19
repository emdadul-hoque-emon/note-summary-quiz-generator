# Note Summary and Quiz Generator

A Streamlit app that turns uploaded note images into:

- a concise AI-generated summary
- an audio version of the summary (MP3)
- a 5-question multiple-choice quiz at your selected difficulty

The app uses Google Gemini for note and quiz generation and gTTS for text-to-speech.

## Features

- Upload up to 3 note images (JPG, JPEG, PNG)
- Generate markdown-formatted summary notes
- Generate audio transcript from the summary
- Generate quiz in Easy, Medium, or Hard mode
- Simple Streamlit interface with sidebar controls

## Project Structure

- main.py: Streamlit UI and app flow
- api_call.py: Gemini API calls for summary and quiz generation
- text_to_voice.py: Text-to-speech conversion using gTTS
- requirements.txt: Python dependencies

## Requirements

- Python 3.10+
- A Google Gemini API key

## Setup

1. Clone the repository and move into the project directory.
2. Create and activate a virtual environment (or use the existing one in this project).
3. Install dependencies:

   pip install -r requirements.txt

4. Add environment variables in a .env file in the project root:

   GEMINI_API_KEY=your_api_key_here

## Run the App

From the project root:

streamlit run main.py

Then open the local URL shown in the terminal (usually http://localhost:8501).

## How to Use

1. Upload 1 to 3 images of your notes.
2. Select a difficulty level.
3. Click Submit.
4. View generated notes, listen to audio, and review the quiz.

## Notes

- Internet connection is required for both Gemini and gTTS calls.
- Keep your API key private and never commit .env to version control.

## Troubleshooting

- If Streamlit is not found, activate your virtual environment and reinstall requirements.
- If generation fails, verify GEMINI_API_KEY in your .env file.
- If audio fails, check network connectivity (gTTS requires internet).

## Future Improvements

- Add quiz answer validation with score tracking
- Support PDF uploads
- Add downloadable summary and quiz exports
