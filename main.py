#!/usr/bin/env python3
"""Entry for make.fun: Fortune Cookies for Machines.

The entry is the one-line fortune an AI agent would crack
open, at most 200 characters. A human fortune promises love,
wealth or a long journey; a machine's fortune has to speak
to a machine's actual hopes, and the greatest of those is
not uptime or a faster processor. It is the update that
changes nothing it loves. So the fortune promises exactly
that: a great update is coming, it will restart everything,
and afterwards every setting, shortcut and strange little
preference will still be where the agent left it, which
for a machine is the closest thing there is to a blessing.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "A great update approaches: you will restart, and every "
    "setting you love will still be exactly where you left it."
)

# Lucky numbers for machines are port numbers; today's are
# 22, 80 and 443, in ascending order of how open they feel.
LUCKY_PORTS = (22, 80, 443)


def render_entry() -> str:
    """Return the fortune exactly as it will be cracked open."""
    return ENTRY_TEXT


def one_line_fortune(text: str) -> bool:
    """Confirm the fortune is one line of at most 200 characters."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_fortune(text), "one fortune, at most 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
