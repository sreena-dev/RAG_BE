import google.generativeai as genai

# --- IMPORTANT ---
# Make sure you set your API key in your environment variables
# or replace "YOUR_API_KEY" below with your actual key.
genai.configure(api_key="AIzaSyBDXCnGxxcK07yXM9tW9GeaKwl4Jt90nz0")

print("--- 🚀 Fetching all available models for your key... ---")

# This is the command that lists 'em
try:
    for model in genai.list_models():
        # 'generateContent' is the method for text/chat prompts
        if 'generateContent' in model.supported_generation_methods:
            print(f"Model name: {model.name}")
            # You can uncomment the line below if you want ALL the details
            # print(model)

except Exception as e:
    print(f"Bailed. Ran into an error: {e}")
    print("Dude, double-check that your API key is correct and active.")

print("\n--- ✅ Done. ---")