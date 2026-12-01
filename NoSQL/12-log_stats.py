#!/usr/bin/env python3
"""Display method counts and status checks from MongoDB Nginx logs."""
from pymongo import MongoClient


def log_stats():
    """Print the required statistics in the specified method order."""
    client = MongoClient("mongodb://127.0.0.1:27017")
    collection = client.logs.nginx
    print("{} logs".format(collection.count_documents({})))
    print("Methods:")
    for method in ["GET", "POST", "PUT", "PATCH", "DELETE"]:
        count = collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))
    count = collection.count_documents({"method": "GET", "path": "/status"})
    print("{} status check".format(count))
    client.close()


if __name__ == "__main__":
    log_stats()
