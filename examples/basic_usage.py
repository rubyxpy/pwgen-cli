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
            "description": "Password without symbols or uppercase",
            "args": ["-l", "25", "--symbols", "false", "--upper", "false"]
        },
        {
            "description": "Password excluding ambiguous characters",
            "args": ["-l", "20", "--ambiguous"]
        },
        {
            "description": "Minimal password (no symbols, no numbers, no uppercase)",
            "args": ["-l", "16", "-s", "false", "-n", "false", "-u", "false"]
        },
    ]

    print("=" * 60)
    print("pwgen-cli Usage Examples")
    print("=" * 60)

    for example in examples:
        print(f"\n{example['description']}:")
        print(f"  Command: pwgen {' '.join(example['args'])}")
        print(f"  Output:  {run_pwgen(example['args'])}")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
