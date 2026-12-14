# pdf-pin-cracker

Recover a forgotten 4-digit numeric password from a PDF **you own** by trying all 10,000 PINs (`0000`–`9999`).

Many documents — bank statements, tax forms, payslips — are protected with a short numeric PIN. If you've forgotten yours, this tool tries every combination and, on a match, writes an unencrypted copy of the file.

> ⚠️ Only use this on PDFs you are authorized to access. It's for recovering your own forgotten passwords, not for bypassing protection on files that aren't yours.

## How it works

It tries each PIN from `0000` to `9999` (leading zeros preserved) using [pikepdf](https://pikepdf.readthedocs.io/) (backed by qpdf). Typical throughput is a few thousand attempts per second, so the full keyspace takes only a few seconds. When the correct PIN is found it prints it and saves a decrypted copy.

## Requirements

- Python 3.7+
- [pikepdf](https://pypi.org/project/pikepdf/)

```bash
pip3 install pikepdf
```

## Usage

```bash
python3 pdf_crack.py /path/to/locked.pdf
```

Options:

| Flag | Description |
| --- | --- |
| `--out /path/to/unlocked.pdf` | Where to write the decrypted copy (default: `<name>.decrypted.pdf` next to the original) |
| `--no-save` | Just print the password; don't write a decrypted copy |

### Example

```
$ python3 pdf_crack.py statement.pdf
Cracking statement.pdf — up to 10,000 combinations...
Trying 7600  (7601/10000, 3,085/s)
*** PASSWORD FOUND: 7620 ***
Decrypted copy written to: statement.decrypted.pdf
```

The original encrypted file is never modified.

## Notes

- If no 4-digit numeric PIN matches, the password is likely longer or contains letters/symbols — this tool won't find it.
- It automatically detects and skips PDFs that aren't password-protected.

## License

[MIT](LICENSE)
