# Contributing

This is a curated directory of public **LLM observability tools**. Listings are
pointers to upstream projects/products (name, vendor, attributes, links) — no
third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with accurate vendor, category,
   open-source/self-host flags, the exact license string, a note, and a repo or
   homepage. Cite a source; omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Record the exact license (some are Elastic-2.0/BSL, not OSI-approved). Open-
  source entries must link a repository.
- `python main.py generate` must leave `README.md` unchanged in CI.
