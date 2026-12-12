# msgcheck-cc

Check commit messages against [Conventional Commits](https://www.conventionalcommits.org/) before they reach your history. It runs locally and fits in a git `commit-msg` hook.

## What it checks

| Rule | Example that fails |
|---|---|
| Header is `type(scope)!: subject` | `Added login` |
| Type is a known type | `feature: add login` |
| Header is at most 72 characters | a 90-character subject |
| No trailing period | `feat: add login.` |
| Blank line before the body | a body on line 2 |

Git comment lines (starting with `#`) are ignored, so the hook works with the default editor template.

## Install

Requires Python 3.10 or newer.

```bash
git clone https://github.com/pr0mptK1ng/msgcheck-cc.git
cd msgcheck-cc
pip install -e .
```

## Usage

```bash
msgcheck-cc check .git/COMMIT_EDITMSG
echo "fix(parser): handle empty input" | msgcheck-cc check
```

Exit codes: `0` valid, `1` problems found, `2` input could not be read.

### Example output

Real output for [`examples/bad_message.txt`](examples/bad_message.txt), which has three problems in one header:

```text
examples\bad_message.txt:line 1: unknown type 'feature' (allowed: feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert)
examples\bad_message.txt:line 1: header is 101 characters (max 72)
examples\bad_message.txt:line 1: subject must not end with a period
```

Piping a bad message (`echo "feature: add login" | msgcheck-cc check`) prints `<stdin>:line 1: unknown type 'feature' ...`.

## Git hook

Save as `.git/hooks/commit-msg` and make it executable:

```sh
#!/bin/sh
msgcheck-cc check "$1"
```

## Use in CI

```yaml
- run: pip install msgcheck-cc
- run: git log -1 --format=%B | msgcheck-cc check
```

## Development

```bash
pip install -e ".[dev]"
pytest
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Security problems: see [SECURITY.md](SECURITY.md). Changes: see [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)
