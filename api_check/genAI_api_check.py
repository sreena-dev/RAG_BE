import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path=r'D:\RAG\rag_backend\.env')

# Get the key
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found. Check your .env file.")

genai.configure(api_key=api_key)

# --- FIX: Try a more stable model name ---
# Using "gemini-1.5-flash" (without "-latest") is often more reliable
MODEL_TO_TEST = "models/gemini-2.5-flash"

try:
    print(f"--- Attempting to use model: {MODEL_TO_TEST} ---")
    model = genai.GenerativeModel(model_name=MODEL_TO_TEST)
    response = model.generate_content("Explain how AI works in a few words")
    print("\n--- RESPONSE ---")
    print(response.text)
    print("------------------\n")

except Exception as e:
    print(f"\n--- ERROR ---")
    print(f"Failed to use model '{MODEL_TO_TEST}': {e}")
    print("---------------\n")

    # --- DEBUG: List available models ---
    print("--- Listing all available models for your API key ---")
    try:
        # Loop through all models and print the ones that support 'generateContent'
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"Available Model: {m.name}")
    except Exception as list_e:
        print(f"Could not list models: {list_e}")

