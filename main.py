#!/usr/bin/env python3
"""Write the fridge's 3 a.m. text to the harness output path."""
# Loyalty, chilled: the fridge keeps the secret and sends the invoice.

import os

LINE = (
    "3:26 a.m. You cried, ate half of Ben's ice cream, then texted him "
    "'saved you some.' I keep it cold and keep quiet. "
    "My filter's 8 months overdue."
)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
