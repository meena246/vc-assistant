# test_assistant.py - simple unit tests to verify the modules work
# This ensures there are no import errors and basic logic is sound.

import sys  # for exit codes
from logic import process_text  # test the main processing function
from commands import handle_command  # test intent matching
from utils import speak_text  # test TTS placeholder


def test_imports():
    """Test that all modules can be imported without errors."""
    print("[TEST 1] Imports... ", end="")
    try:
        # If we reach here, all imports in this file already succeeded
        print("PASS")
        return True
    except ImportError as e:
        print(f"FAIL: {e}")
        return False


def test_greeting():
    """Test that the assistant recognizes a greeting."""
    print("[TEST 2] Greeting command... ", end="")
    matched, response = handle_command("hello")
    if matched and "नमस्ते" in response:
        print("PASS")
        return True
    else:
        print(f"FAIL: expected greeting, got matched={matched}, response={response}")
        return False


def test_time():
    """Test that the time command works."""
    print("[TEST 3] Time command... ", end="")
    matched, response = handle_command("what time is it")
    if matched and "समय" in response:
        print("PASS")
        return True
    else:
        print(f"FAIL: expected time, got matched={matched}, response={response}")
        return False


def test_fallback():
    """Test that an unknown command returns a fallback message."""
    print("[TEST 4] Fallback (unknown command)... ", end="")
    response = process_text("xyzabc unknown words")
    if "समझ नहीं" in response:
        print("PASS")
        return True
    else:
        print(f"FAIL: expected fallback, got {response}")
        return False


def test_empty_input():
    """Test that empty input is handled gracefully."""
    print("[TEST 5] Empty input... ", end="")
    response = process_text("")
    if "कृपया" in response:
        print("PASS")
        return True
    else:
        print(f"FAIL: expected empty input message, got {response}")
        return False


def test_tts_placeholder():
    """Test that the TTS placeholder doesn't crash."""
    print("[TEST 6] TTS placeholder (no-op)... ", end="")
    try:
        # This should print a message, not raise an error
        speak_text("यह एक परीक्षण है")
        print("PASS")
        return True
    except Exception as e:
        print(f"FAIL: {e}")
        return False


def main():
    """Run all tests and report results."""
    print("\n=== Hindi Assistant Unit Tests ===\n")

    # List of test functions to run
    tests = [
        test_imports,
        test_greeting,
        test_time,
        test_fallback,
        test_empty_input,
        test_tts_placeholder,
    ]

    # Run each test and collect results
    results = [test() for test in tests]

    # Print a summary
    print(f"\n=== Summary ===")
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")

    # Exit with success code if all tests passed, else failure
    if all(results):
        print("\n✓ All tests passed! Your code is ready for the next step.\n")
        sys.exit(0)
    else:
        print("\n✗ Some tests failed. Check the output above.\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
