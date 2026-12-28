# ai-dev-sandbox
Isolated AI development workflow sandbox. Synthetic test code only; no production applications, secrets, database or deployment.

## Label normalization

`normalize_label` uses the Python standard library to apply Unicode NFKC,
trim and collapse whitespace to single spaces, and casefold the result.
Non-string inputs raise `TypeError`.

```python
from label_normalizer import normalize_label

normalize_label("  Ｔｅａｍ\tStraße  ")  # "team strasse"
```

Run the tests from the repository root:

```sh
python3 -m unittest discover -s tests -v
```
