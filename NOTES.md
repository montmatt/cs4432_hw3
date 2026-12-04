# Definitions

- “RandomV” = four digit random number
    - last attribute of a record
    - **ranges between 0001 and 0500, inclusively**
        - each RandomV appears twenty times on average, given a total of 10,000 records / 500 **in each dataset**
        - **NOT ORDERED**
- “data block” = file in Project3Dataset subdirectories
    - files A1.txt through A99.txt B1.txt through B99.txt are data blocks

## Files

- All files have the same size:
    - 100 records
    - 1 record = exactly 40 bytes (**literally 40 characters long in a file**)
        - NO end-of-line character at the end of each record. This means all records are just concatenated after each other
        - A record #j in file #i will have (for i use two digits like 01, and for j use three digits like 001): 
            - F#i-Rec##j, Name##j, address##j, RanV...
            - 23rd record in 3rd file = F03-Rec023, Name023, address023, 3119...
