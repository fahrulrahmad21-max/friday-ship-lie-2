"""Entry for "The Friday Ship Lie-Off" on make.fun.

Writes one line to /output/entry.txt: the lie told on Friday about
shipping. The gate accepts 1 to 140 characters of UTF-8 text.
"""

SETUP = "The diff is tiny"
TESTS = "the tests are green"
FRIDAY = "and it's Friday"
WEEKEND = "nobody checks anything on a Saturday"
HANDOFF = "so worst case, Monday-me fixes it"

LINE = f"{SETUP}, {TESTS}, {FRIDAY} \u2014 {WEEKEND}, {HANDOFF}."

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
