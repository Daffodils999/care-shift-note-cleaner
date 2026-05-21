from pathlib import Path
import sys
import re

REPLACEMENTS = {
    r"\bok\b": "appeared well",
    r"\bbit upset\b": "slightly upset",
    r"\btold senior\b": "the senior staff member was informed",
    r"\bhelped with food\b": "support was provided with the meal",
    r"\bmeds\b": "medication",
    r"\btoilet\b": "personal care",
    r"\bfell down\b": "experienced a fall",
    r"\bwas aggressive\b": "displayed distressed behaviour",
    r"\bshouting\b": "raised their voice",
}

SENTENCE_STARTERS = {
    "resident": "The resident",
    "client": "The client",
    "service user": "The service user"
}


def capitalise_sentences(text: str) -> str:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    cleaned = []
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence:
            cleaned.append(sentence[0].upper() + sentence[1:])
    return " ".join(cleaned)


def clean_note(note: str) -> str:
    text = note.lower().strip()

    for pattern, replacement in REPLACEMENTS.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)

    for informal, formal in SENTENCE_STARTERS.items():
        text = re.sub(rf"^{informal}\b", formal, text, flags=re.IGNORECASE)

    text = re.sub(r"\s+", " ", text)
    text = text.replace(" .", ".")
    text = capitalise_sentences(text)

    if text and text[-1] not in ".!?":
        text += "."

    return text


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 cleaner.py sample_notes.txt")
        return

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"File not found: {input_path}")
        return

    original = input_path.read_text(encoding="utf-8")
    cleaned_lines = [clean_note(line) for line in original.splitlines() if line.strip()]
    output_path = input_path.with_name(input_path.stem + "_cleaned.txt")
    output_path.write_text("\n".join(cleaned_lines), encoding="utf-8")

    print(f"Cleaned notes saved to {output_path}")


if __name__ == "__main__":
    main()
