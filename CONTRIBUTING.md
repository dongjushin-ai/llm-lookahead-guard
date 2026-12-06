# Contributing

Thanks for helping. The most useful contributions are:

1. **Model cutoff corrections and additions** in `src/lookahead_guard/data/model_cutoffs.json`. Every entry needs the vendor page you checked (`source`), the vendor's own wording (`stated`) and the date you checked it (`checked`).
2. **New dated events** in `src/lookahead_guard/lexicon.py`, for `LAG104` / `LAG203`.
3. **Real false positives and false negatives**, as an issue with the smallest prompt that reproduces it.

## Development setup

```bash
git clone https://github.com/dongjushin-ai/llm-lookahead-guard.git
cd llm-lookahead-guard
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[dev]" ruff
pytest -q
ruff check src tests examples
```

The package has no runtime dependencies. Please keep it that way: use the standard library only in `src/`.

## Pull requests

- One logical change per pull request, with a test that fails without it.
- Run `pytest -q` and `ruff check src tests examples` before pushing. CI runs both on Python 3.9 to 3.13.
- Add a line under `## [Unreleased]` in `CHANGELOG.md` if users will notice the change.
- If an AI assistant wrote part of the change, say so in the pull request and check every line yourself.

## Releases

Maintainers only: see [docs/releasing.md](docs/releasing.md).
