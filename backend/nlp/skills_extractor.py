import json
import os

# Load the skills dictionary once upon module import
SKILLS_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'skills.json')
try:
    with open(SKILLS_FILE, 'r') as f:
        KNOWN_SKILLS = set(json.load(f))
except FileNotFoundError:
    print("Warning: backend/data/skills.json not found. Skill extraction will be limited.")
    KNOWN_SKILLS = set()

def extract_skills(cleaned_text: str) -> list:
    """
    Extracts explicit skills from the cleaned text based on the predefined dictionary.
    Since cleaned_text is lemmatized and lowercased, matching should be more robust.
    """
    if not cleaned_text:
        return []

    found_skills = set()
    
    # We match multi-word skills first (like "machine learning"), then single words
    # A simple approach: just check if the skill string is a substring of the word/phrase boundaries
    
    text_lower = cleaned_text.lower()
    
    for skill in KNOWN_SKILLS:
        skill_lower = skill.lower()
        # To avoid partial word matches (e.g. matching 'c' inside 'machine'), we can pad with spaces
        # But for n-grams, simple substring matching with boundaries is okay.
        
        # A simple boundary check using string matching:
        # Padded with spaces to ensure it's a discrete word, or start/end of string.
        if f" {skill_lower} " in f" {text_lower} ":
            found_skills.add(skill_lower)

    return list(found_skills)
