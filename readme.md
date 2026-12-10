# Free Dictionary CLI

A lightweight Python command-line tool that looks up English word definitions, phonetics, parts of speech, and example sentences using the **Free Dictionary API** (`https://api.dictionaryapi.dev/`) and `requests`.

## Features

- Prompts interactively for an English word in the terminal
- Displays the word, phonetic transcription (when available), parts of speech, definitions, and example sentences
- Handles missing words (`404`), request timeouts, and network errors cleanly
- Requires no API key

## Prerequisites

- Python 3.10+
- `requests`

## Setup

1. Clone the repository and navigate into the project folder:

```bash
git clone [https://github.com/YOUR_USERNAME/dictionary-cli-python.git](https://github.com/YOUR_USERNAME/dictionary-cli-python.git)
cd dictionary-cli-python
```

2. Install the dependency:

```bash
pip install requests
```

## Usage

Run the script and enter a word when prompted:

```bash
python main.py
```

Example:

```text
Enter your word: example
Word:  example
Phonetic:  /ɪɡˈzɑːmpəl/

Part of Speech: noun
Definition: A thing characteristic of its kind or illustrating a general rule.
Example: It's a good example of how a small change can make a big difference.
```

## API & Attribution

Dictionary entries are provided by the [Free Dictionary API](https://dictionaryapi.dev/).