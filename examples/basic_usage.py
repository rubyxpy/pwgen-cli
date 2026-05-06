#!/usr/bin/env python3
"""Example usage of pwgen-cli demonstrating various password generation options."""

import subprocess
import sys


def run_pwgen(args):
    """Run pwgen command and return output."""
    try:
        result = subprocess.run(
            ['pwgen'] + args,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr}"
    except FileNotFoundError:
        return "Error: pwgen-cli not installed. Run: pip install pwgen-cli"


def main():
    """Demonstrate various password generation scenarios."""
    examples = [
        {
            "description": "Default 16-character password",
            "args": ["16"]
        },
        {
            "description": "Strong 32-character password",
            "args": ["-l", "32"]
        },
        {
            "description": "Password without numbers",
            "args": ["-l", "20", "-n", "false"]
        },
        {
            "description": "Password without symbols",
            "args": ["-l", "20", "-s", "false"]
        },
        {
            "description": "Lowercase only password",
            "args": ["-l", "20", "-u", "false", "-n", "false", "-s", "false"]
        },
        {
            "description": "Password excluding ambiguous characters",
            "args": ["-l", "20", "--ambiguous"]
        },
        {
            "description": "Short PIN-like (numbers only)",
            "args": ["-l", "8", "-u", "false", "-s", "false"]
        },
        {
            "description": "Memorable (no symbols, 12 chars)",
            "args": ["-l", "12", "-s", "false"]
        }
    ]

    print("pwgen-cli Usage Examples")
    print("=" * 60)
    print()

    for example in examples:
        print(f"Example: {example['description']}")
        print(f"Command: pwgen {' '.join(example['args'])}")
        password = run_pwgen(example['args'])
        print(f"Output:  {password}")
        print()

    print("=" * 60)
    print("Tip: Use longer passwords (20+ chars) for better security!")


if __name__ == "__main__":
    main()
