#!/usr/bin/env python3
"""Add hypermedia navigation information to CSV pagination."""
import csv
import math
from typing import Dict, List, Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the half-open slice boundaries for a one-based page."""
    start = (page - 1) * page_size
    return start, start + page_size


class Server:
    """Read and cache a CSV dataset, then serve validated pages."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the dataset cache without reading the file yet."""
        self.__dataset = None

    def dataset(self) -> List[List[str]]:
        """Load the CSV once and exclude its header from the cached rows."""
        if self.__dataset is None:
            with open(self.DATA_FILE, newline="", encoding="utf-8") as stream:
                rows = list(csv.reader(stream))
            self.__dataset = rows[1:]
        return self.__dataset

    def get_page(self, page: int = 1,
                 page_size: int = 10) -> List[List[str]]:
        """Return one page, or an empty list past the end of the dataset."""
        assert type(page) is int and page > 0
        assert type(page_size) is int and page_size > 0
        start, end = index_range(page, page_size)
        return self.dataset()[start:end]

    def get_hyper(self, page: int = 1, page_size: int = 10) -> Dict:
        """Return page data together with forward and backward navigation."""
        data = self.get_page(page, page_size)
        total_pages = math.ceil(len(self.dataset()) / page_size)
        return {
            "page_size": len(data),
            "page": page,
            "data": data,
            "next_page": page + 1 if page < total_pages else None,
            "prev_page": page - 1 if page > 1 else None,
            "total_pages": total_pages,
        }
