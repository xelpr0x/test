"""Simple Hello World application for the xelpr0x/test repository."""

from __future__ import annotations


def get_greeting() -> str:
    """Return the greeting message displayed by the application.

    Returns:
        str: A friendly message that includes the project owner and source.
    """
    return "Hello xelpr0x from Codex"


def main() -> None:
    """Print the greeting to standard output."""
    print(get_greeting())


if __name__ == "__main__":
    main()
