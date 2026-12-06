from __future__ import annotations

import re
import unicodedata


_HANDLE_RE = re.compile(r"^[a-z0-9](?:[a-z0-9._-]{0,61}[a-z0-9])?$")


def canonicalize_address(address: str, *, require_prefix: bool = False) -> str:
    """Return the canonical v0 JustYou address.

    v0 deliberately restricts security-sensitive handles to ASCII. This avoids
    Unicode homoglyph/confusable attacks such as Latin 'e' versus Cyrillic 'е'.
    Rich display names may remain Unicode; the security handle does not.
    """

    if not isinstance(address, str):
        raise TypeError("address must be a string")
    value = unicodedata.normalize("NFKC", address.strip()).lower()
    if require_prefix and not value.startswith("@"):
        raise ValueError("JustYou address must start with @")
    if not value.startswith("@"):
        value = "@" + value
    name = value[1:]
    if not name:
        raise ValueError("JustYou address name is required")
    if not name.isascii():
        raise ValueError("JustYou v0 security handles are ASCII-only")
    if len(name) > 63:
        raise ValueError("JustYou address name exceeds 63 characters")
    if not _HANDLE_RE.fullmatch(name):
        raise ValueError("JustYou address contains invalid characters or separators")
    if ".." in name or "--" in name or "__" in name:
        raise ValueError("JustYou address contains ambiguous repeated separators")
    return "@" + name


def is_canonical_address(address: str) -> bool:
    try:
        return canonicalize_address(address, require_prefix=True) == address
    except (TypeError, ValueError):
        return False
