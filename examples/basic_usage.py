#!/usr/bin/env python3
"""Example usage of pwgen-cli demonstrating various password generation options."""

import subprocess
import sys
from typing import List, Dict, Any


def run_pwgen(args: List[str]) -> str:
    """Run pwgen command and return output.
    
    Args:
        args: Command-line arguments to pass to pwgen
        
    Returns:
        The stdout output from pwgen or an error message
    """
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


def main() -> None:
    """Demonstrate various password generation scenarios."""
    examples: List[Dict[str, Any]] = [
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
            "args": ["-l", "16", "-s", "false"]
        },
        {
            "description": "Lowercase only password",
            "args": ["-l", "24", "-u", "false", "-n", "false", "-s", "false"]
        },
        {
            "description": "Password excluding ambiguous characters",
            "args": ["-l", "20", "--ambiguous"]
        },
    ]

    print("=" * 60)
    print("pwgen-cli Example Usage")
    print("=" * 60)
    print()

    for example in examples:
        print(f"Example: {example['description']}")
        print(f"Command: pwgen {' '.join(example['args'])}")
        output = run_pwgen(example['args'])
        print(f"Result:  {output}")
        print()


if __name__ == "__main__":
    main()
