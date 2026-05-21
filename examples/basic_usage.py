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
            "args": ["-l", "24", "-s", "false"]
        },
        {
            "description": "Lowercase only password",
            "args": ["-l", "16", "-u", "false", "-n", "false", "-s", "false"]
        },
        {
            "description": "No ambiguous characters (excludes 0, O, l, 1, I)",
            "args": ["-l", "20", "--ambiguous"]
        },
        {
            "description": "Simple alphanumeric password",
            "args": ["-l", "12", "--symbols", "false"]
        },
        {
            "description": "Maximum security password",
            "args": ["-l", "40", "-n", "true", "-s", "true", "-u", "true"]
        }
    ]
    
    print("pwgen-cli Usage Examples")
    print("=" * 60)
    print()
    
    for i, example in enumerate(examples, 1):
        print(f"{i}. {example['description']}")
        print(f"   Command: pwgen {' '.join(example['args'])}")
        output = run_pwgen(example['args'])
        print(f"   Result: {output}")
        print()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
