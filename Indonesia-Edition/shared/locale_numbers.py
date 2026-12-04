"""Locale-aware numeric parsing for Indonesian marketplace exports."""
from __future__ import annotations

import re
from typing import Optional


def parse_localized_number(value: object) -> Optional[float]:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    if not text or text.lower() in {"-", "n/a", "na", "null", "none"}:
        return None
    text = re.sub(r"(?i)\b(?:idr|rp)\b", "", text)
    text = text.replace("Rp", "").replace("rp", "")
    text = re.sub(r"[^0-9,.-]", "", text)
    if not text or text in {"-", ".", ","}:
        return None
    sign = -1 if text.startswith("-") else 1
    text = text.lstrip("+-")
    if "," in text and "." in text:
        decimal = "," if text.rfind(",") > text.rfind(".") else "."
        thousands = "." if decimal == "," else ","
        text = text.replace(thousands, "").replace(decimal, ".")
    elif "," in text:
        tail = text.rsplit(",", 1)[-1]
        if len(tail) in (1, 2):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "." in text:
        tail = text.rsplit(".", 1)[-1]
        if len(tail) == 3:
            text = text.replace(".", "")
        else:
            parts = text.split(".")
            text = "".join(parts[:-1]) + "." + parts[-1]
    try:
        return sign * float(text)
    except ValueError:
        return None
