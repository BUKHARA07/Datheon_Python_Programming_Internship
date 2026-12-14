# Datheon Python Programming Internship

A collection of four Python projects completed for the Datheon Python Programming Internship.

## Projects

1. **Hangman** (`hangman/hangman.py`)
   - Interactive word-guessing game using `words.txt`, set-based guess tracking, and 6-stage ASCII art.
   - Run: `python3 hangman/hangman.py`

2. **Portfolio Performance** (`portfolio performance/portfolio.py`)
   - Evaluates stock positions against `constituents.csv` (with optional `yfinance` live prices and offline fallback) and exports `portfolio_summary.csv`.
   - Run: `python3 "portfolio performance/portfolio.py"`

3. **File Organizer** (`file organizer/organizer.py`)
   - Sorts `.pdf`, `.jpg`, `.png`, and `.zip` files into `Documents`, `Images`, and `Archives` folders using `os.scandir()` and `shutil.move()`.
   - Run: `python3 "file organizer/organizer.py" [target_directory]`

4. **FAQ Chatbot** (`chatbot/chatbot.py`)
   - Rule-based conversational assistant powered by `sample_faq.json` with regex keyword matching, state management, and low-confidence fallbacks.
   - Run: `python3 chatbot/chatbot.py`
