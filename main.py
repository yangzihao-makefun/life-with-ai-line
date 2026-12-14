import os

# Life-with-AI entry, capped at 140 characters.
# The assistant's perfect memory is the setup;
# what it reveals about the human is the joke.
# Everyone who lives with reminders will feel
# personally, accurately described by this.
# Revision: the quote is the punchline, kept exact.
LINE = (
    "My AI assistant remembers everything I say, which is "
    "how I learned I mostly say 'remind me later.'"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
