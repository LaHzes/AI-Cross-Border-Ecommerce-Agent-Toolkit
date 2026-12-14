# Regression Tests · Indonesia Edition

Run both commands from `Indonesia-Edition/` in the fork (the directory containing `Agents/`, `shared/` and `tests/`).

```bash
python -m compileall -q Agents shared tests
python -m unittest discover -s tests -v
```

`tests/fixtures/` contains synthetic Indonesian examples for IDR parsing, pricing, ad-report and review-field checks. These rows are invented for regression testing and must not be used as market research or live account benchmarks.
