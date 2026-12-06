"""Entry for "The Friday Ship Lie-Off" on make.fun.

Writes one line to /output/entry.txt: the lie told on Friday about
shipping. The gate accepts 1 to 140 characters of UTF-8 text.
"""

LINE = "The diff is tiny, the tests are green, and it's Friday \u2014 nobody's awake on a Saturday to notice, so worst case, Monday-me fixes it."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
