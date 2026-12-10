from __future__ import annotations

import os

OFFSET_COLUMN1 = 7
OFFSET_COLUMN2 = 16
OFFSET_RANDOM_VALUE = 34
JOIN_LOG_PATH = "join_log.txt"
AGGREGATE_LOG_PATH = "aggregate_log.txt"


class HashTable():
    """
    A HashTable is a dict of lists of records.
    Each dict-key is an arbitrary value that can be defined by a column number or a record's RandomV
    Each dict-value is a list of one or more entire record contents.
    Thus, a HashTable supports hash-based equality joins and group aggregation.
    """
    def __init__(self, dataset_choice: str, num_buckets=50, on_random_value=True):
        """
        Rebuilds the table by an argument num_buckets; default value is 50.
        Initalizes lists of records by keys in order from 1 to num_buckets.
        Should support binary search.
        
        Variables:
        - table (dict): the hash table of lists
        """
        # found a new way to initialize a dict instead of defaultdict :)
        self.dataset_choice = dataset_choice.upper()

        if self.dataset_choice == "A" or self.dataset_choice == "B":
            self.dataset_path = f"Project3Dataset-{self.dataset_choice}"
        else:
            raise ValueError("Dataset choice must either be 'A' or 'B'.")
        
        self.num_buckets = num_buckets
        self.on_random_value = on_random_value

        if self.on_random_value: # for equality join
            self.table = {bucket_num: [] for bucket_num in range(1, self.num_buckets + 1)}
        else: # for aggregation
            self.table = {bucket_num: {"sum": 0, "count": 0} for bucket_num in range(1, self.num_buckets + 1)}

    def get_table(self):
        return self.table

    def get_key_values(self, key):
        return self.table[key]

    def get_record_content_in_block(self, block_content, record_idx):
        offset_record_idx = record_idx * 40
        return block_content[offset_record_idx:offset_record_idx+40]

    def get_records_in_table(self, key):
        return self.table[key]
    
    def get_header_value(self, record_content: str):
        return int(record_content[OFFSET_COLUMN1:OFFSET_COLUMN1+3])

    def get_name_value(self, record_content: str):
        return int(record_content[OFFSET_COLUMN2:OFFSET_COLUMN2+3])

    def get_random_value(self, record_content: str):
        return int(record_content[-7:-3])

    def hash_random_value(self, record_content: str):
        return self.get_random_value(record_content) % self.num_buckets + 1

    def get_block_content(self, block_id):
        try:
            block = f"{self.dataset_choice}{block_id}.txt"
            block_path = os.path.join(self.dataset_path, block)
            with open(block_path, "r") as file:
                return file.read()
        except:
            print(f"Failed to access block content with '{block_path}'.")
    
    def insert_record(self, record_content) -> None:
        if len(record_content) == 40:
            if self.on_random_value: # for equality join: make RandomV the key
                bucket = self.hash_random_value(record_content)
                
                bucket_group = self.table[bucket]     # removes squiggly lines
                assert isinstance(bucket_group, list) # removes squiggly lines

                bucket_group.append(record_content)

            else: # for aggregation: Make Col2 the key
                bucket = self.get_name_value(record_content)
                random_value = self.get_random_value(record_content)


                bucket_group = self.table[bucket]     # removes squiggly lines
                assert isinstance(bucket_group, dict) # removes squiggly lines

                bucket_group["sum"] += random_value
                bucket_group["count"] += 1
        else:
            print("Record content is not exactly 40 bytes.")

    def fill_table(self):
        try:
            for block_id in range(1, 100):
                block_content = self.get_block_content(block_id)
                if block_content:
                    record_count = int(len(block_content) / 40)
                    for record_idx in range(record_count):
                        record_content = self.get_record_content_in_block(block_content, record_idx)
                        self.insert_record(record_content)
        except Exception:
            print(f"Failed to process block {block_id}.")
            raise

