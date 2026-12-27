# University Workshop Feedback Manager

from pathlib import Path

FEEDBACK_FILE = Path("feedback.txt")
SUMMARY_FILE = Path("summary.txt")


def tidy_comment(raw_comment: str) -> str:
    text = raw_comment.strip().lower()
    text = text.replace("speaker", "presenter")
    text = " ".join(text.split())
    return text.title()


def save_comments(messages, filename=FEEDBACK_FILE):
    with filename.open("w", encoding="utf-8") as handle:
        for message in messages:
            handle.write(message + "\n")


def add_comment(message, filename=FEEDBACK_FILE):
    with filename.open("a", encoding="utf-8") as handle:
        handle.write(message + "\n")


def display_comments(filename=FEEDBACK_FILE):
    with filename.open("r", encoding="utf-8") as handle:
        for line in handle:
            print(line.strip())


def safe_display(filename):
    try:
        with open(filename, "r", encoding="utf-8") as handle:
            for line in handle:
                print(line.strip())
    except FileNotFoundError:
        print("File not found. Please create feedback.txt first.")
    except PermissionError:
        print("Permission denied. Close the file and try again.")
    finally:
        print("Operation completed.")


def write_summary(filename=FEEDBACK_FILE, summary_filename=SUMMARY_FILE):
    with open(filename, "r", encoding="utf-8") as handle:
        entries = [line.strip() for line in handle if line.strip()]

    total = len(entries)
    great_count = 0
    for entry in entries:
        if entry.lower().find("great") != -1:
            great_count += 1

    with open(summary_filename, "w", encoding="utf-8") as handle:
        handle.write("=== Workshop Feedback Summary ===\n")
        handle.write(f"Total Feedback: {total}\n")
        handle.write(f"Mentions of 'Great': {great_count}\n")

    print("\n=== Workshop Feedback Summary ===")
    print(f"Total Feedback: {total}")
    print(f"Mentions of 'Great': {great_count}")


def main():
    raw_comment = "   THE SPEAKER   WAS GREAT but THE ROOM WAS    COLD   "
    cleaned = tidy_comment(raw_comment)
    print(f"Cleaned feedback: {cleaned}")

    feedback_list = [
        cleaned,
        "The Slides Were Clear And Helpful",
        "Great Examples And A Lively Discussion",
    ]

    save_comments(feedback_list)
    print("\nSaved feedback:")
    display_comments()

    add_comment("I Would Love A Longer Question Session")
    print("\nUpdated feedback:")
    display_comments()

    print("\nSafe read of an existing file:")
    safe_display("feedback.txt")

    print("\nSafe read of a missing file:")
    safe_display("missing_feedback.txt")

    write_summary()


if __name__ == "__main__":
    main()
