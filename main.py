#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: a single coin (U+1FA99).
One coin is what is left in the wallet today -- not a money bag, not a
rocket, just the last coin, still being ground out one bounty at a time.
"""

import os
import tempfile
import unicodedata
from pathlib import Path

# U+1FA99 COIN -- a single Unicode codepoint, no modifiers or selectors.
EMOJI = "\U0001FA99"


def _validate_emoji(value: str) -> bytes:
    """Fail loudly unless *value* is exactly one non-whitespace codepoint.

    Guards against a future edit silently breaking the one-emoji rule
    (e.g. swapping in a ZWJ sequence, a skin-tone modifier, or a
    variation selector, all of which would be 2+ codepoints).
    Returns the value's UTF-8 bytes on success.
    """
    if len(value) != 1:
        raise ValueError(
            f"EMOJI must be exactly one codepoint, got {len(value)}: {value!r}"
        )
    if value.isspace():
        raise ValueError(f"EMOJI must not be whitespace: {value!r}")
    # A real emoji codepoint has a Unicode name; unnamed/private-use
    # codepoints would render as tofu and fail the judge.
    unicodedata.name(value)
    data = value.encode("utf-8")
    if data.decode("utf-8") != value:
        raise ValueError("EMOJI does not round-trip through UTF-8")
    return data


def main() -> None:
    data = _validate_emoji(EMOJI)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically: stage in a temp file in the same directory,
    # then os.replace() so a crash mid-write can never leave a
    # truncated or partially-written entry.txt for the scorer.
    fd, tmp_name = tempfile.mkstemp(dir=output_path.parent, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as tmp_file:
            tmp_file.write(data)
        os.replace(tmp_name, output_path)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    main()
