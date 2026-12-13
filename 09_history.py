
import argparse
import json
from datetime import datetime
from pathlib import Path
from config import MODEL, client


# Folder for saving conversations
CHAT_DIR = Path("chats")
CHAT_DIR.mkdir(exist_ok=True)


# Safely get token usage values
def usage_value(usage, key):
    if usage is None:
        return 0

    value = getattr(usage, key, 0)
    return value or 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--resume", help="Path to a saved chat JSON file")
    args = parser.parse_args()

    history = []
    session_tokens = 0

    # Load previous conversation if a file is provided
    if args.resume:
        history = json.loads(
            Path(args.resume).read_text(encoding="utf-8")
        )
        print("Resumed:", args.resume)

    print("\nStateless Chat with Gemini")
    print("Type 'quit' to save and exit.")
    print("Type '/reset' to clear conversation history.")

    while True:
        user_text = input("\nYou: ").strip()

        if not user_text:
            continue

        if user_text.lower() in {"quit", "exit"}:
            break

        if user_text.lower() == "/reset":
            history = []
            session_tokens = 0
            print("History cleared.")
            continue

        # Add the user's message to history
        history.append({
            "type": "user_input",
            "content": [
                {"type": "text", "text": user_text}
            ],
        })

        try:
            # Send complete history without server-side storage
            interaction = client.interactions.create(
                model=MODEL,
                input=history,
                store=False,
            )

            # Add Gemini's response steps to history
            for step in interaction.steps:
                history.append(step.model_dump())

            # Read token usage
            usage = interaction.usage

            input_tokens = usage_value(
                usage, "total_input_tokens"
            )
            output_tokens = usage_value(
                usage, "total_output_tokens"
            )
            total_tokens = usage_value(
                usage, "total_tokens"
            )

            session_tokens += total_tokens

            print("\nGemini:", interaction.output_text)

            print("\nToken Usage:")
            print("Input tokens:", input_tokens)
            print("Output tokens:", output_tokens)
            print("Turn total tokens:", total_tokens)
            print("Session total tokens:", session_tokens)

        except Exception as exc:
            print("Request failed:", exc)

    # Save conversation history as JSON
    filename = datetime.now().strftime(
        "chat_%Y%m%d_%H%M%S.json"
    )

    save_path = CHAT_DIR / filename

    save_path.write_text(
        json.dumps(history, indent=2),
        encoding="utf-8",
    )

    print("\nSaved conversation:", save_path)


if __name__ == "__main__":
    main()