from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
prompt = "Summarize the content of the images in note form in 100 words. Make sure to include all necessary markdown formatting."

def generate_note(images):
  response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images, prompt]
  )
  return response.text

def generate_quiz(images, difficulty):
  quiz_prompt = f"Based on the following images, generate a quiz with 5 questions with multiple choice options and answers. The quiz should be of {difficulty} difficulty level. Format the questions and answers in markdown format."
  response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images, quiz_prompt]
  )
  return response.text