"""Your Fridge Light Saw Everything at 3 A.M.

Writes a single line (160 characters or fewer) to /output/entry.txt
for the make.fun judge. The scene: the fridge light watches somebody
eat the last cold fried chicken at 3 a.m., mumble an excuse, hide the
evidence, and prepare to blame the dog at breakfast.
"""

import os

LINE = (
    "3 a.m. I watched you whisper 'quality control' at the last cold "
    "fried chicken, bury the bone, and rehearse blaming the dog, "
    "your accomplice, not your alibi."
)


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    # Brief elements: the hour, the mumbled excuse, the concrete
    # leftover, who gets blamed, and the final turn.
    for detail in (
        "3 a.m.",
        "quality control",
        "cold fried chicken",
        "dog",
        "accomplice, not your alibi",
    ):
        if detail not in text:
            raise ValueError(f"missing brief element: {detail}")
    return text


def main():
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
