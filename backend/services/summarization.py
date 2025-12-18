from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

class SummarizationService:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    def summarize(self, text: str) -> str:
        prompt = f"Write a concise summary of the following text:\n\n{text}\n\nSummary:"
        
        response = self.client.models.generate_content(
            model="models/gemini-2.0-flash",
            contents=prompt
        )
        
        return response.text
