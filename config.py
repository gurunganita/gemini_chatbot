from dotenv import load_dotenv
from google import genai
load_dotenv()
MODEL = "gemini-3.5-flash-lite"
client = genai.Client() # reads GEMINI_API_KEY from the environment