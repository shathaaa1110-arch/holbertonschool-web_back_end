#!/usr/bin/env python3
"""Replace the topics of all school documents matching a name."""


def update_topics(mongo_collection, name, topics):
    """Set the topics array on every school with the supplied name."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
