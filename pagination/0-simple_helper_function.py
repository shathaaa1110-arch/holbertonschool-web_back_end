#!/usr/bin/env python3
"""Convert one-based pagination arguments into list slice boundaries."""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the half-open slice boundaries for a one-based page."""
    start = (page - 1) * page_size
    return start, start + page_size
