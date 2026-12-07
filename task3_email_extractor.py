import os
import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "emails.txt"

EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"


def main():
    if not os.path.exists(INPUT_FILE):
        # Create a sample file so the script can be tried right away
        with open(INPUT_FILE, "w") as f:
            f.write("Contact: alice@example.com, bob.smith@mail.org\n"
                    "Support: help@company.co.in\n"
                    "Duplicate: alice@example.com\n")
        print(f"'{INPUT_FILE}' not found - created a sample one.")

    with open(INPUT_FILE, "r") as f:
        text = f.read()

    emails = sorted(set(re.findall(EMAIL_PATTERN, text)))  # unique + sorted

    with open(OUTPUT_FILE, "w") as f:
        f.write("\n".join(emails))

    print(f"Found {len(emails)} unique email(s). Saved to '{OUTPUT_FILE}':")
    for e in emails:
        print(" -", e)


if __name__ == "__main__":
    main()
