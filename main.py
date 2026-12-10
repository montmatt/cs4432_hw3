from __future__ import annotations

import time
from queries import equality_join, greater_than, aggregate

HASH_JOIN_STR = "="
LOOP_JOIN_STR = ">"
HASH_AGGR_STR = "GROUP"
HASH_VALID_AGGR_STRINGS = ["SUM", "AVG"] # must have truncated aggregate string to [:3] beforehand
HASH_VALID_DATA_CHOICES = ["A", "B"] # must have truncated relevant string to [:1] beforehand

READY_STRING = "Program is ready and waiting for user command."
USAGE = \
"""
Guide:
Hash-Based Join)               SELECT A.Col1, A.Col2, B.Col1, B.Col2 FROM A, B WHERE A.RandV = B.RandomV
Block-Level Nested-Loop Join)  SELECT count(*) FROM A, B WHERE {A, B}.RandomV > {A, B}.RandomV
Hash-Based Aggregation)        SELECT Col2, {SUM(RandomV), AVG(RandomV)} FROM {A, B} GROUP BY Col2
"""

def main():
    try:
        print(f"{USAGE}")

        while True:
            print(f"\n{READY_STRING}")

            line = input().rstrip("\n").replace(",", "") # ignore commas for simplicity
            if line == "":
                continue
            args = line.split()

            if args[0] != "SELECT":
                print(f"Unknown Command.\n{USAGE}")
                continue

            # ## Valid command-line arguments with positions:
            # # Section 2:
            # - SELECT[0] A.Col1[1], A.Col2[2], B.Col1[3], B.Col2[4] 
            #   FROM[5] A[6], B[7] 
            #   WHERE[8] A.RandV[9] =[10] B.RandomV[11]
            # ---> important positions: [10]
            # ---> max SQL command length = 12
            #
            # # Section 3:
            # - SELECT[0] count(*)[1] 
            #   FROM[2] A[3], B[4] 
            #   WHERE[5] A.RandomV[6] >[7] B.RandomV[8]
            # ---> important positions: [7]; [6], [8]
            # ---> max SQL command length = 9
            # - ASSUMPTION: positions [6] and [8] can be either A.RandomV or B.RandomV 
            #               with the opposite in the other
            #
            # # Section 4:
            # - SELECT[0] Col2[1], <AggregationFunction(RandomV)>[2] 
            #   FROM[3] <Dataset>[4] 
            #   GROUP[5] BY[6] Col2[7]
            # ---> important positions: [5]; [2], [4]
            # ---> max SQL command length = 8
            # - <AggregationFunction(RandomV)> and <Dataset> are the only variable arguments
            # - <AggregationFunction(RandomV)> can be either "SUM(RandomV)" or "AVG(RandomV)"
            # - <Dataset> can either be "A" or "B"
            #
            # Note: For mock implementation sake, I only check important positions 
            #       and assume all other arguments in the SQL command are fixed.
            # So, I just check the following:
            # - Section 2: =[10] (important)
            # - Section 3: >[7] (important); [6], [8]
            # - Section 4: GROUP[5] (important); [2], [4]

            args_length = len(args)

            if args_length == 12 and args[10] == HASH_JOIN_STR: # "=" Section 2 Case: Hash-Based Join
                start_time = time.perf_counter_ns()

                equality_join()

                end_time = time.perf_counter_ns()
                query_time = (end_time - start_time) / 1_000_000
                print(f"Query Time (ms): {query_time}")

            elif args_length == 9 and args[7] == LOOP_JOIN_STR: # ">", Section 3 Case: Block-Level Nested-Loop Join
                dataset1_choice = args[6][:1].upper() # either "A" or "B"
                dataset2_choice = args[8][:1].upper() # either "A" or "B", should be opposite of dataset_str1

                if not (dataset1_choice in HASH_VALID_DATA_CHOICES 
                        and dataset2_choice in HASH_VALID_DATA_CHOICES):
                    print(f"Unknown Command.\n{USAGE}")
                    continue
                
                if dataset1_choice == dataset2_choice:
                    print("I am not supporting greater-than on just one dataset, bruh.")
                    continue

                start_time = time.perf_counter_ns()
                
                greater_than(dataset1_choice, dataset2_choice)

                end_time = time.perf_counter_ns()
                query_time = (end_time - start_time) / 1_000_000
                print(f"Query Time (ms): {query_time}")

            elif args_length == 8 and args[5].upper() == HASH_AGGR_STR: # "GROUP", Section 4 Case: Hash-Based Aggregation
                function_str = args[2][:3].upper() # should be just "SUM" or "AVG"
                dataset_choice = args[4].upper() # either "A" or "B"

                if not (function_str in HASH_VALID_AGGR_STRINGS 
                        and dataset_choice in HASH_VALID_DATA_CHOICES):
                    print(f"Unknown Command.\n{USAGE}")
                    continue

                start_time = time.perf_counter_ns()

                aggregate(function_str, dataset_choice)

                end_time = time.perf_counter_ns()
                query_time = (end_time - start_time) / 1_000_000
                print(f"Query Time (ms): {query_time}")

            else:
                print(f"Unknown Command.\n{USAGE}")

            continue

    except (EOFError, KeyboardInterrupt):
        print("\nExiting...")

if __name__ == "__main__":
    main()