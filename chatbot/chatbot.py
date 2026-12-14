# 1. Create 'chatbot.py'.
# 2. Define intent response dictionaries or load questions from a JSON dataset.
# 3. Normalize user input (lowercase, strip whitespace, regex keyword extraction).
# 4. Implement conversational state management (greeting -> intent identification -> resolution -> exit).
# 5. Provide graceful fallbacks when query confidence is low.

import json
import re
from pathlib import Path

STOP_WORDS = {"what", "are", "your", "how", "do", "i", "my", "when", "will", "the", "a", "is", "of"}
EXIT_WORDS = {"exit", "quit", "bye", "goodbye"}


def load_faq_data(filepath: Path) -> dict:
    """Load greetings and FAQ entries from a JSON file."""
    with filepath.open("r", encoding="utf-8") as f:
        return json.load(f)


def normalize_input(text: str) -> tuple[str, set[str]]:
    """Lowercase, strip whitespace, and extract meaningful keywords via regex."""
    cleaned = text.strip().lower()
    tokens = set(re.findall(r"[a-z0-9]+", cleaned))
    keywords = tokens - STOP_WORDS
    return cleaned, keywords


def find_best_faq(keywords: set[str], faqs: list[dict]) -> tuple[str | None, float]:
    """Score FAQ entries by keyword overlap and return best answer with confidence."""
    if not keywords:
        return None, 0.0

    best_answer = None
    best_score = 0.0

    for item in faqs:
        _, q_keywords = normalize_input(item["question"])
        if not q_keywords:
            continue
        overlap = len(keywords & q_keywords)
        score = overlap / len(q_keywords)
        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    return best_answer, best_score


def run_chatbot() -> None:
    """Run the FAQ chatbot with state management."""
    data = load_faq_data(Path(__file__).parent / "sample_faq.json")
    greetings = set(data.get("greetings", []))
    faqs = data.get("faqs", [])

    state = "greeting"
    print("Bot: Hello! I'm the internship FAQ assistant. Ask me a question or type 'bye' to exit.")

    while state != "exit":
        user_input = input("You: ")
        cleaned, keywords = normalize_input(user_input)

        if not cleaned:
            print("Bot: Please type a message so I can help you.")
            continue

        if cleaned in EXIT_WORDS or keywords & EXIT_WORDS:
            state = "exit"
            print("Bot: Goodbye! Have a great day.")
            break

        if cleaned in greetings or (state == "greeting" and keywords & greetings):
            state = "intent_identification"
            print("Bot: Hi there! How can I help you today?")
            continue

        state = "intent_identification"
        answer, confidence = find_best_faq(keywords, faqs)

        if answer and confidence >= 0.3:
            state = "resolution"
            print(f"Bot: {answer}")
        else:
            print(
                "Bot: I'm not sure I understand. You can ask about operating hours, "
                "project submission, or certificates."
            )


if __name__ == "__main__":
    run_chatbot()
