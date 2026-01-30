import os
import json
import pandas as pd
import pyarrow.parquet as pq

def test():
    print("Testing brick...")
    if not os.path.exists("brick/cyanometdb.parquet"):
        print("Error: Parquet file missing")
        exit(1)
    
    if not os.path.exists(".bb/brick.jsonld"):
        print("Error: brick.jsonld missing")
        exit(1)
        
    df = pd.read_parquet("brick/cyanometdb.parquet")
    print(f"Rows: {len(df)}")
    if 'smiles' not in df.columns:
        print("Error: smiles column missing")
        exit(1)
    
    print("Test passed")

if __name__ == "__main__":
    test()
