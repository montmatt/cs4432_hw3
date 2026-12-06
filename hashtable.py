from __future__ import annotations

class HashTable():
    """
    A HashTable is a dict of lists of records.
    Each dict-key is an arbitrary value that can be defined by a column number or a record's RandomV
    Each dict-value is a list of one or more entire record contents.
    Thus, a HashTable supports hash-based equality joins and group aggregation.
    """
    def __init__(self):
        """
        Variables:
        - table (dict): the hash table of lists
        """
        self.table = {}

    def initalize(self, num_buckets=50):
        """
        Rebuilds the table by an argument num_buckets; default value is 50.
        Initalizes lists of records by keys in order from 0 to num_buckets - 1.
        Should support binary search.
        """
        self.table.clear()
        self.table.update({bucket_num: [] for bucket_num in range(num_buckets)})
        # found a new way to initialize a dict instead of defaultdict :)