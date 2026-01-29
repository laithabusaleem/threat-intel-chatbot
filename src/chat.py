import sys
from src.chain import ThreatIntelChain


def main():
    """Interactive CLI for threat intelligence chatbot."""
    print("Initializing Threat Intelligence Chatbot...")
    chain = ThreatIntelChain()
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

            print(f"Response:\n{result['answer']}\n")
            print(f"Sources: {', '.join(result['sources'])}\n")
            print("-" * 80 + "\n")

        except KeyboardInterrupt:
            print("\nExiting.")
            break
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
