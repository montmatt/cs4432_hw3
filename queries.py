from __future__ import annotations

import os
from hashtable import HashTable

EQUALITY_RESULTS_PATH = "equality_results.txt"
GREATER_THAN_RESULTS_PATH = "greater_than_results.txt"
SUM_RESULTS_PATH = "sum_results.txt"
AVG_RESULTS_PATH = "avg_results.txt"

def equality_join():
    num_buckets = 50
    hash_table = HashTable("A", num_buckets=num_buckets)
    hash_table.fill_table(on_random_value=True) # Build with RandomV as the key

    datasetB_path = "Project3Dataset-B"
    try:
        with os.scandir(datasetB_path) as b_blocks: # "read Dataset-B ..."
            with open(EQUALITY_RESULTS_PATH, "w", encoding="utf-8") as results_file:
                for block_id, b_block_path in enumerate(
                    sorted(b_blocks, key=lambda block: int(block.name[1:-4])), # enforces sorted directory
                    start=1
                ): # "file-by-file ..."
                    with open(b_block_path.path, "r") as b_block_file:
                        b_block_content = b_block_file.read()
                        for b_record_id in range(len(b_block_content) // 40): # "record-by-record ..."

                            # "For each record, apply the same hash function ..."
                            b_record = hash_table.get_record_content_in_block(b_block_content, b_record_id)
                            b_record_hash = hash_table.hash_random_value(b_record)

                            # "to know which bucket to [access] ..."
                            a_record_content_list = hash_table.get_table_values(b_record_hash)

                            # "Now apply the join condition between b_record and a_record"
                            for a_record in a_record_content_list:
                                a_random_value = hash_table.get_random_value(a_record)
                                b_random_value = hash_table.get_random_value(b_record)

                                # "If the join condition is met, i.e., A.RandomV = B.RandomV ..."
                                if a_random_value == b_random_value:

                                    # "Then you need to produce an output record with the needed columns ..."
                                    a_record_columns = a_record[:19]
                                    b_record_columns = b_record[:19]
                                    results_file.write(f"{a_record_columns}, {b_record_columns}\n")

                    print(f"Done with block {block_id}")
        
        print("Done with equality join.\n")
                     
    except Exception as e:
        raise


def greater_than(dataset1_path: str, dataset2_path: str):
    return None

def aggregate(function_str: str, dataset_choice: str):
    hash_table = HashTable(dataset_choice.upper(), num_buckets=100)
    hash_table.fill_table(on_random_value=False) # Build with Col2 as the key




### Helper Functions ###

def _average(random_value_list: list[int]) -> float:
    return sum(random_value_list) / len(random_value_list)

# def _sum(...) is too trivial to make for a new function

# if __name__ == "__main__":
#     equality_join()