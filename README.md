# Care Shift Note Cleaner

A simple Python tool that turns rough care shift notes into clearer professional wording using rule-based cleaning. It does not use AI or send data anywhere.

Important: this project uses fake sample notes only. Never use real resident, patient, or care-home data in a public repository.

## Features

- Removes slang and unclear phrasing
- Expands common abbreviations
- Adds clearer sentence structure
- Keeps the original meaning
- Saves cleaned notes to a new file

## How to run

```bash
python3 cleaner.py sample_notes.txt
```

## Example

Input:

```text
resident was ok but bit upset at lunch. helped with food. told senior.
```

Output:

```text
The resident appeared well but became slightly upset at lunch. Support was provided with the meal. The senior staff member was informed.
```

## Future improvements

- Add a checklist for safeguarding-sensitive language
- Add configurable word replacement rules
- Add a private local-only GUI
