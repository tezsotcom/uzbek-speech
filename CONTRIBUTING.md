# Contributing to uzbek-speech

Thank you for helping build open Uzbek speech technology.

## Ways to contribute

- Improve Python code or tests.
- Review Uzbek Latin and Cyrillic language behavior.
- Suggest legally usable datasets or evaluation resources.
- Improve documentation, examples, and translations.
- Report bugs or propose focused experiments.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
ruff check .
```

Please keep changes focused, add tests for behavior changes, and explain any
data or model licensing assumptions in the pull request.

## Data contributions

Do not upload recordings, transcripts, or personal information unless the
repository documents a clear legal basis, speaker consent, and redistribution
license. See [`docs/data-policy.md`](docs/data-policy.md).
