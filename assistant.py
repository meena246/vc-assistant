# assistant.py - entrypoint for the text-based Hindi assistant
# Each line has a short comment explaining its purpose (beginner-friendly).

from logic import process_text  # import the main text-processing function


def main():
    # Print a short welcome message when the program starts
    print("Welcome to the Offline Hindi Assistant (text mode).")
    # Tell the user how to exit the program
    print("Type 'exit' or 'quit' to stop.")

    # Run a simple read-eval-print loop (REPL)
    while True:
        try:
            # Read a line of text from the user and remove leading/trailing spaces
            user_input = input("You: ").strip()
        except EOFError:
            # Handle end-of-file (Ctrl-D) gracefully
            print("\nGoodbye.")
            break

        # If the user just pressed enter, ask them to type something
        if not user_input:
            print("Assistant: कृपया कुछ टाइप करें (please type something).")
            continue

        # Allow the user to exit using friendly words
        if user_input.lower() in ("exit", "quit"):
            print("Assistant: अलविदा (Goodbye).")
            break

        # Send the typed text to the processing function and get a reply
        response = process_text(user_input)

        # Print the assistant's response to the console
        print("Assistant:", response)


if __name__ == "__main__":
    # Run main() only when this file is executed directly
    main()
