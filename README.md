# CS4432 Project 3: Implementing a Simplified Version of Join and Aggregation in DBMS + ISU (All Three Problems)

### Student Identification
- Name: Matthew Montero
- Student ID: 901012612

## Project Structure

Key Files:

- [`hashtable.py`](hashtable.py): *Hash table class based for equality (Section 2) and aggregation (Section 4) queries*
- [`queries.py`](queries.py): *Queries for equality, greater-than, and aggregation built off of Sections 2, 3, & 4. Imports [`hashtable.py`](hashtable.py)*
- [`main.py`](): *The program to run. Imports [`hashtable.py`](hashtable.py) and [`queries.py`](queries.py)*
- Files with "`_results.txt`" contain results for all queries EXCEPT greater-than.

## Section I: Compiling

### To Compile

This is a Python project that runs on version 3.12 or later. 
There are no packages or external dependencies required as everything is built from scratch.
A virtual environment is not necessary.

### To Execute

1) Ensure ALL FILES are in the same main directory. For graders, the "Project3" is the main directory even though it is not named "Project3".
    - For [`Project3Dataset-A`](Project3Dataset-A), put this under the main directory. Ensure all .txt files are ONLY in this subdirectory.
    - For [`Project3Dataset-B`](Project3Dataset-B), put this under the main directory. Ensure all .txt files are ONLY in this subdirectory.

2) Execute `python main.py` (Windows/Linux) or `python3 main.py` (Mac)

3) Enter the following commands when prompted, in any order. Each query creates a new data structure object and is not dependent on previous commands. There is a guide during execution.
    - **Hash-Based Join**
        - `SELECT A.Col1, A.Col2, B.Col1, B.Col2 FROM A, B WHERE A.RandomV = B.RandomV`
    - **Block-Level Nested-Loop Join**
        - `SELECT count(*) FROM A, B WHERE {A, B}.RandomV > {A, B}.RandomV`
            - WHERE: Use one of A or B for the first dataset and the opposite letter for the second dataset, on the predicate condition.
            - *I made this design decision to allow switching the order of datasets on the greater-than (>) predicate. That is, you can perform B.RandomV > A.RandomV instead of just A.RandomV > B.RandomV*
    - **Hash-Based Aggregation** (sum and average only)
        - `SELECT Col2, {SUM(RandomV), AVG(RandomV)} FROM {A, B} GROUP BY Col2`
            - SELECT: Use only one of `SUM(RandomV)` or `AVG(RandomV)`
            - FROM: Use only one of `A` or `B`

4) Outputs
    - During query processing, the program outputs what was accessed in either dataset or hash table for all queries into the terminal. This it NOT the same as query results.
    - Query results for **Hash-Based Join** and **Hash-Based Aggregation** are written into files, without logs:
        - [`equality_results.txt`](equality_results.txt)
        - [`sum_A_results.txt`](sum_A_results.txt)
        - [`avg_A_results.txt`](avg_A_results.txt)
        - [`sum_B_results.txt`](sum_B_results.txt)
        - [`avg_B_results.txt`](avg_B_results.txt)
    - Query results for **Block-Level Nested-Loop Join** are only printed in the terminal, with logs printed before the results.
    - At the end of each query, the execution time in milliseconds is provided in the terminal.

5) Terminate with a keyboard interrupt.
    - `Ctrl+C`

## Section II: Missed Parts

🎉🎉🎉
I believed I implemented everything! Everything works on my end :DDD
🎉🎉🎉

## Section III: Design Decisions

### [`hashtable.py`](hashtable.py)

- Since equality join and aggregation both utilize hash tables, I designed their data structures to use the same class (i.e., [`hashtable.py`](hashtable.py)) that implements both use cases.
    - For equality join, there are 50 buckets, each key representing a hash value from 1-50; they are 1-indexed. Each value is a list of records (as the entire record content) for the assiciated hash value, from the hard-coded dataset (i.e., [`Project3Dataset-A`](Project3Dataset-A)).
    - For aggregation, each key represents a block from the specified dataset; they are 1-indexed. Each value is aggregate values of the count and sum for the associated block key.

### [`queries.py`](queries.py)

- This only contains the query processing functions. It does not track execution time.
- For the greater-than query, I added the option to switch the order of datasets on the greater-than (>) predicate. That is, you can perform `B.RandomV > A.RandomV` instead of just `A.RandomV > B.RandomV`

### [`main.py`]()

- This only calls the query functions and tracks execution time. It does not contain those query processing functions.

### Miscellaneous

- Due to the large datasets that may cause terminal overflows, most query results were written to some "`_results.txt`" file.

## Section IV: Test Cases And Results

The test cases were made by me.

```bash
python3 main.py

# Section 2: Hash-Based Equality Join
SELECT A.Col1, A.Col2, B.Col1, B.Col2 FROM A, B WHERE A.RandomV = B.RandomV # refer to equality_results.txt (after running)
...
Done with equality join.
Query Time (ms): 315.49

# Section 3: Nested-Loop Greater-Than Join
SELECT count(*) FROM A, B WHERE A.RandomV > B.RandomV
...
48183340
Done with greater-than query.
Query Time (ms): 5647.580417

SELECT count(*) FROM A, B WHERE B.RandomV > A.RandomV
...
49630704
Done with greater-than query.
Query Time (ms): 6044.626625

# Section 4: Hash-Based Aggregation
SELECT Col2, SUM(RandomV) FROM A GROUP BY Col2 # refer to sum_A_results.txt (after running)
...
Done with aggregation.
Query Time (ms): 28.124625

SELECT Col2, AVG(RandomV) FROM A GROUP BY Col2 # refer to avg_A_results.txt (after running)
...
Done with aggregation.
Query Time (ms): 21.565833

SELECT Col2, SUM(RandomV) FROM B GROUP BY Col2 # refer to sum_B_results.txt (after running)
...
Done with aggregation.
Query Time (ms): 29.03175

SELECT Col2, AVG(RandomV) FROM B GROUP BY Col2 # refer to avg_B_results.txt (after running)
...
Done with aggregation.
Query Time (ms): 20.559209
```
