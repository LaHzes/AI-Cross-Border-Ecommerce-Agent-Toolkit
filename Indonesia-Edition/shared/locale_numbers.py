#!/usr/bin/env python3
"""Locale-aware numeric parsing for Indonesian ecommerce exports.

The parser intentionally preserves the original source value at call sites and
returns ``None`` for values that cannot be interpreted safely.
"""
from __future__ import annotations

import re
from typing import Any

_CURRENCY_RE = re.compile(
    r"(?i)(?:\bIDR\b|\bRp\.?\s*|\bUSD\b|US\$|\$|¥|€|£|元)"
)
_NULLS = {"", "-", "--", "—", "n/a", "na", "null", "none", "nan", "tidak ada", "暂无", "无"}


def _grouped(parts: list[str]) -> bool:
    return bool(parts and 1 <= len(parts[0]) <= 3 and all(len(p) == 3 for p in parts[1:]))


def parse_localized_number(raw: Any, locale: str = "id-ID", default: float | None = None,
                           kind: str = "decimal") -> float | int | None:
    """Parse a localized number.

    ``id-ID`` treats dot as the usual thousands separator and comma as decimal,
    while accepting comma-grouped exports when the groups are unambiguous.
    ``kind='int'`` strips grouping punctuation and returns an integer.
    """
    if raw is None:
        return default
    if isinstance(raw, bool):
        return int(raw)
    if isinstance(raw, (int, float)):
        return int(raw) if kind == "int" else float(raw)

    text = str(raw).strip()
    if text.lower() in _NULLS:
        return default
    negative = False
    if text.startswith("(") and text.endswith(")"):
        negative, text = True, text[1:-1]
    text = _CURRENCY_RE.sub("", text).replace("%", "").replace("\u00a0", " ")
    text = re.sub(r"\s+", "", text)
    if text.startswith("-"):
        negative, text = True, text[1:]
    elif text.startswith("+"):
        text = text[1:]
    text = re.sub(r"[^0-9.,]", "", text)
    if not text or not re.search(r"\d", text):
        return default

    if kind == "int":
        digits = re.sub(r"\D", "", text)
        if not digits:
            return default
        value = int(digits)
        return -value if negative else value

    locale_key = locale.lower()
    if "," in text and "." in text:
        # The right-most separator is the decimal separator.
        if text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "," in text:
        parts = text.split(",")
        if locale_key == "id-id":
            if _grouped(parts):
                text = "".join(parts)
            else:
                text = ".".join(parts[:-1]) + ("." + parts[-1] if len(parts[-1]) <= 2 else parts[-1])
        else:
            if _grouped(parts):
                text = "".join(parts)
            else:
                text = ".".join(parts)
    elif "." in text:
        parts = text.split(".")
        # Dot-grouped IDR values (e.g. Rp 1.234.567) are accepted even when
        # an English export locale is selected for other columns.
        if _grouped(parts):
            text = "".join(parts)
        else:
            text = ".".join(parts[:-1]) + ("." + parts[-1] if len(parts[-1]) <= 2 else parts[-1])

    try:
        value = float(text)
    except ValueError:
        return default
    if negative:
        value = -value
    return int(value) if kind == "int" and value.is_integer() else value
