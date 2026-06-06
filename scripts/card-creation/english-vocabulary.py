import csv
import json
import os
import time
import google.generativeai as genai

# ==========================================
# CONFIGURATION
# ==========================================
# Set your API key here or as an environment variable
API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
INPUT_FILE = "words.txt"
OUTPUT_FILE = "anki_import.csv"

genai.configure(api_key=API_KEY)

# Use the Gemini 1.5 Flash model (fast, cheap, great for text/JSON extraction)
model = genai.GenerativeModel('gemini-1.5-flash')

# The prompt instructs the model to apply the specific flashcard strategies
SYSTEM_PROMPT = """
You are an expert linguistics tutor helping a native English speaker expand their advanced vocabulary.
For the provided word, generate a JSON object with the following keys:
1. "cloze_sentence": An evocative, adult-level sentence using the word. The target word MUST be formatted as an Anki cloze deletion with a simplified synonym hint. Format exactly like this: {{c1::target_word::simple_hint}}. Do not capitalize the target word inside the cloze unless it is a proper noun.
2. "casual_definition": A simplified, conversational definition (how you would explain it to a friend).
3. "collocations": 2-3 common collocations (words it frequently pairs with).

Example for "sequestered":
{
  "cloze_sentence": "The high-profile jury was {{c1::sequestered::isolated or hidden away}} in a hotel for weeks to shield them from media influence.",
  "casual_definition": "Kept isolated or hidden away from other people or distractions.",
  "collocations": "sequestered jury, sequestered away, carbon sequestration"
}
"""

def generate_flashcard_data(word):
    """Calls the API to generate the flashcard content."""
    prompt = f"{SYSTEM_PROMPT}\n\nTarget word: {word}"
    
    try:
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
            )
        )
        return json.loads(response.text)
    except Exception as e:
        print(f"Error generating data for '{word}': {e}")
        return None

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} not found. Please create it with one word per line.")
        return

    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        words = [line.strip() for line in f if line.strip()]

    print(f"Found {len(words)} words. Starting generation...\n")

    flashcards = []
    
    for word in words:
        print(f"Processing: {word}...")
        data = generate_flashcard_data(word)
        
        if data:
            # We map "cloze_sentence" to the 'Text' field (Front of card)
            # We combine definition and collocations for the 'Back Extra' field
            text_field = data.get("cloze_sentence", "")
            
            back_extra_field = (
                f"<b>Definition:</b> {data.get('casual_definition', '')}<br><br>"
                f"<b>Common Collocations:</b> {data.get('collocations', '')}"
            )
            
            flashcards.append([text_field, back_extra_field, "python_script_import"])
        
        # Respect API rate limits (adjust if needed)
        time.sleep(1) 

    # Write to CSV
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile, delimiter=',', quoting=csv.QUOTE_MINIMAL)
        # No header row needed for Anki
        writer.writerows(flashcards)

    print(f"\nSuccess! Generated {len(flashcards)} flashcards and saved to {OUTPUT_FILE}.")

if __name__ == "__main__":
    main()
