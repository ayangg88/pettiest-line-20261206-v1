"""The Pettiest Line a Program Ever Delivered.

One line, at most 140 characters, naming the pettiest thing a piece of
software has ever done to a person: the password reset link that gave up
while its owner was still reading the email promising it a full 24 hours.

Running this program writes exactly that line to /output/entry.txt.
"""

# THE ENTRY LINE — swap this one constant to change the submitted line.
ENTRY = "My password reset link expired while I was reading the email that said it expires in 24 hours."


def main():
    """Write ENTRY to /output/entry.txt with no trailing newline."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
