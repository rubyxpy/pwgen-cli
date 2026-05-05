# pwgen-cli

A simple command-line password generator with customizable options for length, character sets, and security.

## Installation

```bash
pip install pwgen-cli
```

## Usage

```bash
pwgen 16                    # Generate 16-character password
pwgen -l 32 -n false         # 32 chars without numbers
pwgen --symbols false --upper false  # No symbols, no uppercase
```

## Options

- `-l, --length`: Password length (default: 16)
- `-n, --numbers`: Include numbers (default: true)
- `-s, --symbols`: Include symbols (default: true)
- `-u, --upper`: Include uppercase letters (default: true)
- `--ambiguous`: Exclude ambiguous characters (0, O, l, 1, I)

Lightweight, zero-dependency, works everywhere.

