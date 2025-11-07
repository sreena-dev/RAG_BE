# File: backend/app/services/gemini_service.py

# no need to run this file directly

import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()
import asyncio  # Import asyncio


# ... (genai.configure... block) ...

class GeminiService:
    def __init__(self, model_name: str = "models/gemini-2.5-flash-lite"):
        try:
            self.model = genai.GenerativeModel(model_name)
            print(f"--- GeminiService initialized with model: {model_name} ---")
        except Exception as e:
            print(f"Error initializing GenerativeModel: {e}")
            raise

    async def generate_text_async(self, prompt: str) -> str:  # <--- RENAMED
        """
        Generates text based on a given prompt asynchronously.

        Args:
            prompt (str): The input prompt for the model.

        Returns:
            str: The generated text response.
        """
        try:
            # Use the asynchronous version of the method
            response = await self.model.generate_content_async(prompt)  # <--- AWAIT
            return response.text

        except Exception as e:
            print(f"Error during async text generation: {e}")
            return "Error: Unable to generate response."


# --- Singleton Instance ---
gemini_service = GeminiService()