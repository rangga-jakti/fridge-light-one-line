"""Your Fridge Light Saw Everything at 3 A.M.

Writes a single line (160 characters or fewer) to /output/entry.txt
for the make.fun judge. The scene: at 3:12 a.m. the fridge light
watches somebody finish their sister's birthday cake, mumble an
excuse about emotional support calories, and frame the dog for
breakfast. The frosting receipt is the evidence.
"""

import os

LINE = (
    "3:12 a.m. You finished your sister's birthday cake, whispered "
    "'emotional support calories,' and framed the dog for breakfast. "
    "I keep the frosting receipt."
)


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text or text.strip() != text:
        raise ValueError("entry must be one unpadded line")
    # Brief elements: the hour, the concrete leftover, the mumbled
    # excuse, who gets blamed at breakfast, and the final turn.
    for detail in (
        "3:12 a.m.",
        "sister's birthday cake",
        "emotional support calories",
        "framed the dog for breakfast",
        "frosting receipt",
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
