#!/usr/bin/env python3
"""Read all documents from a MongoDB collection."""


def list_all(mongo_collection):
    """Return a list of documents, including an empty list when none exist."""
    return list(mongo_collection.find())
