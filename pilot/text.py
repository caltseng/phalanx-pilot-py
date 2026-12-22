"""Text helpers."""


def slugify(text: str) -> str:
    """Return a lowercase, hyphen-separated slug for ``text``."""
    slug = "".join(ch if ch.isalnum() else " " for ch in text.lower())
    return "-".join(slug.split())


def truncate(text: str, width: int, suffix: str = "...") -> str:
    """Shorten ``text`` to ``width`` characters, including ``suffix`` if cut."""
    suffix_length = len(suffix)
    if width < suffix_length:
        raise ValueError("width must be at least the length of suffix")
    if len(text) <= width:
        return text
    return text[:width - suffix_length] + suffix


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())
