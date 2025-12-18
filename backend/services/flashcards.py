from google import genai
from typing import List, Dict
import json
import os
from dotenv import load_dotenv

load_dotenv()

class FlashcardService:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    def generate_flashcards(self, text: str, count: int = 5) -> List[Dict[str, str]]:
        prompt = f"""
        Generate {count} flashcards from the following text.
        Return the result as a JSON array of objects, where each object has a 'front' and 'back' key.
        Do not include any other text or markdown formatting, just the raw JSON array.
        
        Text:
        {text}
        
        Flashcards:
        """
        
        response = self.client.models.generate_content(
            model="models/gemini-2.0-flash",
            contents=prompt
        )
        
        try:
            content = response.text.strip()
            # Handle potential markdown code blocks
            if content.startswith("```json"):
                content = content[7:]
            if content.endswith("```"):
                content = content[:-3]
            
            flashcards = json.loads(content.strip())
            return flashcards
        except json.JSONDecodeError:
            # Fallback or retry logic could go here
            return []
