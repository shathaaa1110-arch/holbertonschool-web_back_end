#!/usr/bin/env python3
"""Annotate access to an arbitrary sequence's first element."""
from typing import Any, Optional, Sequence


def safe_first_element(lst: Sequence[Any]) -> Optional[Any]:
    """Return the first element, or None when the sequence is empty."""
    if lst:
        return lst[0]
    return None
