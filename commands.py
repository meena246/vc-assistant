# commands.py - simple keyword-based intent handling
# This module maps user text to short responses using keywords.

import datetime  # used for time-related responses


def handle_command(text):
    """Return (matched:bool, response:str).

    The handler performs simple keyword checks. This is intentionally basic
    for a beginner-friendly, hackathon-ready prototype. Replace with
    a proper NLU or rule system later.
    """
    # Normalize text for simpler checks
    t = text.lower()

    # Greeting keywords (English + Hindi)
    if any(k in t for k in ("hello", "hi", "हेलो", "नमस्ते")):
        return True, "नमस्ते! मैं आपकी कैसे मदद कर सकता हूँ?"

    # Time-related questions (simple heuristic)
    if "time" in t or "समय" in t or "कितने" in t:
        now = datetime.datetime.now()  # current local time
        # Format hours and minutes for the response
        return True, "वर्तमान समय " + now.strftime("%H:%M")

    # Help / guidance
    if "help" in t or "सहायता" in t:
        return True, "आप मुझसे सामान्य प्रश्न पूछ सकते हैं, जैसे समय पूछना या नमस्ते बोलना।"

    # A silly fallback command to demonstrate extendability
    if "joke" in t or "मज़ाक" in t:
        return True, "मैं जोक नहीं जानता, पर चिंता मत करो — मैं सीख रहा हूँ!"

    # No keywords matched: indicate no match
    return False, ""
