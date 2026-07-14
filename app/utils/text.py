"""Text helpers used by presentation layers."""
import re

def compact_whitespace(value: str) -> str:
    """Normalize user-provided whitespace without changing wording."""
    return re.sub(r"\s+", " ", value).strip()
