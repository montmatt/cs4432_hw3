from __future__ import annotations

import os

OFFSET_BOUND = 3
OFFSET_COLUMN1 = 7
OFFSET_COLUMN2 = 16
OFFSET_RANDOM_VALUE = 34
RANDOM_VALUE_HASH = 501
JOIN_LOG_PATH = "join_log.txt"
AGGREGATE_LOG_PATH = "aggregate_log.txt"


class HashTable():
    """
    A HashTable is a dict of lists of records.
    Each dict-key is an arbitrary value that can be defined by a column number or a record's RandomV
    Each dict-value is a list of one or more entire record contents.
    Thus, a HashTable supports hash-based equality joins and group aggregation.
    """
    def __init__(self, dataset_choice, num_buckets=50):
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
            self.table = {bucket_num: [] for bucket_num in range(1, num_buckets + 1)}
        else:
            raise ValueError("Dataset choice must either be 'A' or 'B'.")

    def get_record_content(self, block_content, record_id):
        offset_record = record_id * 40
        return block_content[offset_record:offset_record+40]
    
    def get_header_value(self, record_content: str):
        return int(record_content[OFFSET_COLUMN1:OFFSET_COLUMN1+OFFSET_BOUND])

    def get_name_value(self, record_content: str):
        return int(record_content[OFFSET_COLUMN2:OFFSET_COLUMN2+OFFSET_BOUND])

    def get_random_value(self, record_content: str):
        return int(record_content[OFFSET_RANDOM_VALUE:OFFSET_RANDOM_VALUE+OFFSET_BOUND])

    def hash_random_value(self, record_content: str):
        return self.get_random_value(record_content) % RANDOM_VALUE_HASH

    def get_block_content(self, block_id):
        try:
            block = f"{self.dataset_choice}{block_id}.txt"
            block_path = os.path.join(self.dataset_path, block)
            with open(block_path, "r") as file:
                return file.read()
        except:
            print(f"Failed to access block content with '{block_path}'.")
    
    def insert_record(self, record_content, on_random_value=True) -> None:
        if len(record_content) == 40:
            if on_random_value:
                bucket = self.hash_random_value(record_content)
                self.table[bucket] = record_content
                try:
                    with open(JOIN_LOG_PATH, "a", encoding="utf-8") as file:
                        file.write(f"Inserted {self.table[bucket]}...\n")
                except Exception as e:
                    print(e)
            else:
                bucket = self.get_name_value(record_content)
                self.table[bucket] = record_content
                try:
                    with open(AGGREGATE_LOG_PATH, "a", encoding="utf-8") as file:
                        file.write(f"Inserted {self.table[bucket]}...\n")
                except Exception as e:
                    print(e)
        else:
            print("Record content is not exactly 40 bytes.")

    def fill_table(self, on_random_value=True):
        for block_id in range(1, 100):
            block_content = self.get_block_content(block_id)
            if block_content:
                record_count = int(len(block_content) / 40)
                for record_id in range(record_count):
                    record_content = self.get_record_content(block_content, record_id)
                    self.insert_record(record_content, on_random_value)
            else:
                print(f"Failed to unpack block {block_id} content.")
                break

