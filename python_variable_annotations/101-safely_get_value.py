#!/usr/bin/env python3
"""Annotate a mapping lookup with a generic fallback value."""
from typing import Any, Mapping, TypeVar, Union

T = TypeVar("T")


def safely_get_value(dct: Mapping, key: Any,
                     default: Union[T, None] = None) -> Union[Any, T]:
    """Return the mapped value when present, otherwise the fallback."""
    if key in dct:
        return dct[key]
    return default
