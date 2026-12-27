# University Workshop Feedback Manager
# Author: George Amoako
# Course: CS 101 - Introduction to Programming
#
# A small command-line program that:
#   1. Cleans one raw feedback message with built-in string methods.
#   2. Writes, reads and appends feedback messages in a text file.
#   3. Reads files safely using structured exception handling.
#   4. Counts mentions of the word "great" and writes a short summary.

from pathlib import Path

FEEDBACK_FILE = Path("feedback.txt")
SUMMARY_FILE = Path("summary.txt")


# Question 1: String manipulation
def clean_feedback(raw: str) -> str:
    """Clean one raw feedback message.

    Steps:
      1. Remove leading and trailing whitespace (strip).
      2. Convert to lowercase (lower).
      3. Replace "speaker" with "presenter" (replace).
      4. Collapse runs of whitespace to single spaces (split + join).
      5. Convert the result to title case (title).
    """
    s = raw.strip().lower()
    s = s.replace("speaker", "presenter")
    s = " ".join(s.split())
    return s.title()


# Question 2: Writing, reading and appending
def write_feedback(messages, filename=FEEDBACK_FILE):
    """Write a list of messages to a file, one per line (overwrites)."""
    with filename.open("w", encoding="utf-8") as file:
        for message in messages:
            file.write(message + "\n")


def append_feedback(message, filename=FEEDBACK_FILE):
    """Append a single message to the end of the file."""
    with filename.open("a", encoding="utf-8") as file:
        file.write(message + "\n")


def print_feedback(filename=FEEDBACK_FILE):
    """Print each feedback line without trailing newline characters."""
    with filename.open("r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())


# Question 3: Exception handling
def read_feedback(filename):
    """Read a file safely with specific exception handling.

    Handles:
      - FileNotFoundError : the file does not exist.
      - PermissionError   : the program lacks access rights.

    Always prints "Operation completed." via the finally block.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("File not found. Please create feedback.txt first.")
    except PermissionError:
        print("Permission denied. Close the file and try again.")
    finally:
        print("Operation completed.")


# Question 4: Counting mentions and summary
def summarize_feedback(filename=FEEDBACK_FILE, summary_filename=SUMMARY_FILE):
    """Count feedback entries and mentions of 'great' (case-insensitive).

    Writes the summary to summary.txt and prints it to the console.
    """
    with open(filename, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]

    total = len(lines)
    great_count = 0
    for line in lines:
        if "great" in line.lower():
            great_count += 1

    with open(summary_filename, "w", encoding="utf-8") as file:
        file.write("=== Workshop Feedback Summary ===\n")
        file.write(f"Total Feedback: {total}\n")
        file.write(f"Mentions of 'Great': {great_count}\n")

    print("\n=== Workshop Feedback Summary ===")
    print(f"Total Feedback: {total}")
    print(f"Mentions of 'Great': {great_count}")


def main():
    # Question 1: clean one raw message
    raw = "   THE SPEAKER   WAS GREAT but THE ROOM WAS    COLD   "
    cleaned = clean_feedback(raw)
    print(f"Cleaned feedback: {cleaned}")

    # Question 2: write, read and append
    feedback_list = [
        cleaned,
        "The Slides Were Clear And Helpful",
        "Great Examples And A Lively Discussion",
    ]

    write_feedback(feedback_list)

    print("\nSaved feedback:")
    print_feedback()

    append_feedback("I Would Love A Longer Question Session")

    print("\nUpdated feedback:")
    print_feedback()

    # Question 3: read files safely
    print("\nSafe read of an existing file:")
    read_feedback("feedback.txt")

    print("\nSafe read of a missing file:")
    read_feedback("missing_feedback.txt")

    # Question 4: summarize
    summarize_feedback()


if __name__ == "__main__":
    main()