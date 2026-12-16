# Contributing to seqtoolkit

Thanks for helping! This is a beginner-friendly project.

## Good first issues
Look for the **good first issue** label. Good starter contributions:
- Add a new sequence utility with tests (e.g. Hamming distance)
- Improve docstrings or README examples
- Add edge-case tests
- Fix a bug from the issue tracker

## How to contribute
1. Fork the repo and create a branch: `git checkout -b my-change`
2. Make your change. Keep it dependency-free (standard library only).
3. Add or update tests in `tests/`.
4. Run: `python -m unittest discover -s tests -v` — all tests must pass.
5. Open a pull request describing what you changed and why.

## Style
- Plain, readable Python; docstrings with a small example for new functions.
- No external dependencies without discussion in an issue first.
