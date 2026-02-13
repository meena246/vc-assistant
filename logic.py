# logic.py - processing layer: receives text and returns a response
# This file keeps logic separate from I/O so it's easier to test and extend.

from commands import handle_command  # import the command handler


def process_text(text):
    """Process user text and return a response string.

    Steps:
    - normalize input
    - if empty, ask user to type
    - delegate to the command handler
    - return a fallback when nothing matches
    """
    # Ensure the input is a string and trim whitespace
    text = str(text).strip()

    # If user sent an empty string after trimming, ask for input
    if not text:
        return "कृपया कुछ टाइप करें।"

    # Ask the command handler whether the text matched an intent
    matched, response = handle_command(text)

    # If a command matched, return its response
    if matched:
        return response

    # No command matched: return a polite fallback message
    return "माफ़ कीजिए, मैं यह समझ नहीं पाया। (I didn't understand.)"
