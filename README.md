# Archivegrid

A small, offline catalogue checker for archival box and folder inventories.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/flow.svg" alt="Archivegrid workflow" width="100%">

## What it does
- Checks required accession, storage and date fields.
- Detects duplicate accession identifiers and invalid or reversed date ranges.
- Searches titles, identifiers and locations without case sensitivity.
- Reads CSV locally; no account, network or third-party package is needed.

## Run
Python 3.10+:
```bash
python3 main.py validate examples/collection.csv
python3 main.py find examples/collection.csv "oral history"
```
Exit status is non-zero when validation finds issues. CSV columns: `accession,box,folder,title,start_date,end_date`; dates use ISO format `YYYY-MM-DD`.

## Test
```bash
python3 -m unittest discover -s tests -v
```

## Layout
- `main.py` — CLI and reusable validation/search functions.
- `tests/` — regression tests.
- `examples/` — synthetic sample catalogue.
- `assets/flow.svg` — animated workflow graphic.

## Scope
This validates the stated CSV contract; it is not an archival standards certification system. Back up source inventories before editing them.

## Contributing
Open an issue with a minimal sample that contains no private collection data. Add a regression test for behavior changes.

## License
MIT. See [LICENSE](LICENSE).
