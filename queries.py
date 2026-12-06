from __future__ import annotations

import argparse
from hashtable import HashTable

def equality_join():
    hash_table = HashTable("a", num_buckets=50)
    hash_table.fill_table(on_random_value=True)

def predicate_join():
    return None

def aggregate(function: str):
    return None

if __name__ == "__main__":
    equality_join()