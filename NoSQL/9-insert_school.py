#!/usr/bin/env python3
"""Insert a school document built from keyword arguments."""


def insert_school(mongo_collection, **kwargs):
    """Insert one document and return the identifier assigned by MongoDB."""
    return mongo_collection.insert_one(kwargs).inserted_id
