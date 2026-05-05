"""
main.py — Entry point. Run this file to start the CLI agent.

This file only handles the user-facing terminal loop.
All AI logic lives in agent.py, tools in tools.py, prompt in prompt.py.
"""

from agent import run_agent


def main():
    print("=" * 46)
    print("         AI Agent CLI Tool")
    print("  Powered by Groq  |  llama-3.3-70b")
    print("  Type 'exit' or press Ctrl+C to quit")
    print("=" * 46)
    print()
    print("  Try: 'Clone the Scaler Academy website'")
    print()

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit", "bye"):
                print("Goodbye!")
                break

            run_agent(user_input)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

        except Exception as e:
            print(f"  [ERROR] {e}")


if __name__ == "__main__":
    main()
