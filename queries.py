from __future__ import annotations

import os
from hashtable import HashTable

EQUALITY_RESULTS_PATH = "equality_results.txt"

def equality_join():
    try:
        num_buckets = 50
        hash_table = HashTable("A", num_buckets=num_buckets, on_random_value=True)
        hash_table.fill_table() # Build with RandomV as the key

        with os.scandir("Project3Dataset-B") as b_blocks: # "read Dataset-B ..."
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
                            a_record_content_list = hash_table.get_key_values(b_record_hash)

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
                     
    except:
        raise


GREATER_THAN_RESULTS_PATH = "greater_than_results.txt"

def greater_than(dataset1_choice: str, dataset2_choice: str):
    try:
        dataset1_path = f"Project3Dataset-{dataset1_choice}"
        dataset2_path = f"Project3Dataset-{dataset2_choice}"
        greater_than_count = 0 # "Maintain the count of the records matching the [predicate]"

        # "loop over each file in [the first dataset] ... repeat the process"
        with os.scandir(dataset1_path) as outer_blocks:
            for outer_block_id, outer_block_path in enumerate(
                    sorted(outer_blocks, key=lambda block: int(block.name[1:-4])), # enforces sorted directory
                    start=1
                ): # "for each file ..."

                # "assume the available memory is limited and can only hold at most ... one block (file)"
                with open(outer_block_path.path, "r") as outer_block_file:
                    outer_block_content = outer_block_file.read()
                    outer_record_count = int(len(outer_block_content) / 40)

                    # "store the records of that [block] in memory ..." --> list of records (strs)
                    outer_block_list = []
                    for outer_record_idx in range(outer_record_count): # "record-by-record ..."
                        offset_outer_record_idx = outer_record_idx * 40
                        outer_record_content = outer_block_content[offset_outer_record_idx:offset_outer_record_idx+40]
                        outer_block_list.append(outer_record_content)

                    # "loop over the entire [second dataset] ..."
                    with os.scandir(dataset2_path) as inner_blocks:
                        for inner_block_id, inner_block_path in enumerate(
                                sorted(inner_blocks, key=lambda block: int(block.name[1:-4])),
                                start=1
                            ): # "file-by-file ..."

                            with open(inner_block_path, "r") as inner_block_file:
                                inner_block_content = inner_block_file.read()
                                inner_record_count = int(len(inner_block_content) / 40)

                                for inner_record_idx in range(inner_record_count): # "record-by-record ..."
                                    offset_inner_record_idx = inner_record_idx * 40
                                    inner_record_content = inner_block_content[offset_inner_record_idx:offset_inner_record_idx+40]

                                    # "compare each record with the records you have in memory ..."
                                    inner_record_random_value = inner_record_content[-7:-3]
                                    for outer_list_idx in range(len(outer_block_list)):
                                        outer_list_record_content = outer_block_list[outer_list_idx]
                                        outer_record_random_value = outer_list_record_content[-7:-3]

                                        if outer_record_random_value > inner_record_random_value:
                                            greater_than_count += 1

                            print(f"Done with {dataset2_choice}_{inner_block_id}")

                print(f"Done with {dataset1_choice}_{outer_block_id}")

        print(f"{greater_than_count}")
        print("Done with greater than query.\n")
    except:
        raise


def aggregate(function_str: str, dataset_choice: str):
    try:
        num_buckets = 100
        # "Maintain a hash table ..."
        
        hash_table = HashTable(dataset_choice.upper(), num_buckets=num_buckets, on_random_value=False)
        hash_table.fill_table() # Build with Col2 as the key

        match function_str.upper():
            case "SUM":
                results_path = f"sum_{dataset_choice.upper()}_results.txt"
            case "AVG":
                results_path = f"avg_{dataset_choice.upper()}_results.txt"
            case _:
                print("Invalid aggregate results function.")
                return

        with open(results_path, "w", encoding="utf-8") as results_file:
            for col2_key in range(1, len(hash_table.get_table()) + 1):
                
                # "retrieve the aggregate values"
                bucket_group = hash_table.get_key_values(col2_key)
                assert isinstance(bucket_group, dict) # removes squiggly lines

                if bucket_group["count"] == 0:
                    continue

                if function_str.upper() == "SUM":
                    aggregate_result = bucket_group["sum"]
                else:
                    aggregate_result = round(bucket_group["sum"] / bucket_group["count"], 4)
                
                results_file.write(f"Name{col2_key:03d}, {aggregate_result}\n")
                print(f"Done with block {col2_key}")
            
        print("Done with aggregation.\n")
                        
    except:
        raise
