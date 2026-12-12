# Contributing

1. Fork the repo and create a branch: `git checkout -b feature/short-name`.
2. Install the dev setup: `pip install -e ".[dev]"`.
3. Add a test in `tests/` for every new rule, including one message that should pass.
4. Run `pytest` and check the example file before you open a pull request.
5. Open a pull request that says which rule you added or changed and why.

Every new rule needs a clear error message that tells the author what to change.
