"""A tired wallet leaves a one-line Yelp review of its owner's spending."""
import os

ENTRY = '★★☆☆☆ He bought a $189 ergonomic chair, then ate gas-station sushi on the floor beside it while his savings app rounded up the purchase.'


def validate_entry(text: str) -> str:
    """Gate rules: a single non-blank line of 1 to 199 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} characters, limit is 199"
    return text


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
