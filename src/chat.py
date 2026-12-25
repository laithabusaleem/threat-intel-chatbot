import re
import sys

from src.chain import ThreatIntelChain

# C0/C1 control characters except tab and newline. Without ESC, a terminal prints
# the rest of an escape sequence as ordinary text.
CONTROL_CHARS = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")


def printable(text: str) -> str:
    """Remove control characters so model or document text cannot drive the terminal."""
    return CONTROL_CHARS.sub("", text)


def main():
    """Interactive CLI for threat intelligence chatbot."""
    print("Initializing Threat Intelligence Chatbot...")
    try:
        chain = ThreatIntelChain()
    except Exception as e:
        print(f"Could not start: {e}")
        sys.exit(1)
    print("Ready. Type 'quit' or 'exit' to exit.\n")

    while True:
        try:
            user_input = input("Query> ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["quit", "exit"]:
                print("Exiting.")
                break

            print("\nAnalyzing...\n")
            result = chain.query(user_input)

            print(f"Response:\n{printable(result['answer'])}\n")
            print(f"Sources: {printable(', '.join(result['sources']))}\n")
            print("-" * 80 + "\n")

        except (KeyboardInterrupt, EOFError):
            print("\nExiting.")
            break
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
