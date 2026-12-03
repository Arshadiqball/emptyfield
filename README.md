# emptyfield

A form receipt is kept only when every field has a value, and it is never submitted.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `formstop` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_emptyfield.py
```
