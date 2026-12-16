# Muse Python Test

A small Python project created by Muse to test writing code, running tests,
and pushing to GitHub.

It provides a tiny text-statistics library:

- `word_count(text)` — number of words in a string
- `most_common_word(text)` — the most frequent word (case-insensitive)
- `reading_time_minutes(text, words_per_minute=200)` — estimated reading time

## Running the tests

```bash
python3 -m unittest discover -s tests -v
```

No third-party dependencies are required.
