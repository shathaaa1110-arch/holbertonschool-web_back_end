#!/usr/bin/env python3
"""Paginate stable row indexes while tolerating deleted dataset entries."""
import csv
from typing import Dict, List, Optional


class Server:
    """Keep original row indexes stable when records are deleted."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize independent caches for the rows and their indexes."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List[str]]:
        """Return CSV rows without the header, caching the initial data."""
        if self.__dataset is None:
            with open(self.DATA_FILE, newline="", encoding="utf-8") as stream:
                rows = list(csv.reader(stream))
            self.__dataset = rows[1:]
        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List[str]]:
        """Map each original position to its row without renumbering it."""
        if self.__indexed_dataset is None:
            self.__indexed_dataset = dict(enumerate(self.dataset()))
        return self.__indexed_dataset

    def get_hyper_index(self, index: Optional[int] = None,
                        page_size: int = 10) -> Dict:
        """Return surviving rows from an index and the next stable cursor."""
        if index is None:
            index = 0
        assert type(index) is int
        assert type(page_size) is int and page_size > 0
        dataset = self.indexed_dataset()
        end = len(self.dataset())
        assert 0 <= index < end
        data = []
        cursor = index
        while cursor < end and len(data) < page_size:
            if cursor in dataset:
                data.append(dataset[cursor])
            cursor += 1
        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": cursor,
        }
