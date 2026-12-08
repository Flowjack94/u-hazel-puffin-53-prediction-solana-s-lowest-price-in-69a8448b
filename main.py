"""Write the predicted lowest SOL price for the next 24 hours."""

LINE = "$57.20 — SOL broke today's $58.68 low after an 18% 7-day slide, with the next support at the $56.49 low from Dec 6."


def main():
    # Write the single predicted-low line, one line, UTF-8, with a newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
