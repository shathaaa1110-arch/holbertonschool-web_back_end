#!/usr/bin/env python3
"""Find schools that include a requested topic in their topics array."""


def schools_by_topic(mongo_collection, topic):
    """Return all documents whose topics array contains the given value."""
    return list(mongo_collection.find({"topics": topic}))
