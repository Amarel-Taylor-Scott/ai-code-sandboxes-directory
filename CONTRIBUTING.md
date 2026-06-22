# Contributing

This is a curated directory of public **code-sandbox tools**. Listings are
pointers to upstream projects/products (name, vendor, attributes, links) — no
third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with accurate vendor, category,
   open-source flag, the exact license, a note, and a repo or homepage.
   Cite a source; omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Use `proprietary` for closed services; record the actual OSS license otherwise.
  Open-source entries must link a repository.
- `python main.py generate` must leave `README.md` unchanged in CI.
