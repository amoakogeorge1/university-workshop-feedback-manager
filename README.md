# University Workshop Feedback Manager

A small Python command-line program that demonstrates string manipulation, file handling, structured exception handling, and basic text analysis using only the standard library.

This project was developed for the **Unit 7 Assignment Activity** of a Computer Science course at the University of the People.

## Features

- **String cleanup** — uses `strip()`, `lower()`, `replace()`, `split()`, `join()`, and `title()` to standardise raw feedback text.
- **File I/O** — writes, reads, and appends feedback messages in `feedback.txt`.
- **Safe file reads** — handles `FileNotFoundError` and `PermissionError` with a `finally` block.
- **Summary report** — counts total feedback entries and mentions of the word "great" (case-insensitive), then writes the result to `summary.txt` and the console.

## Requirements

- **Python 3.8 or later** (uses `pathlib` and f-strings).
- No third-party packages are required.

## Usage

Clone the repository and run the script:

```bash
git clone https://github.com/<your-username>/university-workshop-feedback-manager.git
cd university-workshop-feedback-manager
python feedback_manager.py
```

## Project structure

```
.
├── feedback_manager.py   # Main program
├── README.md             # This file
└── .gitignore            # Ignored runtime files
```
