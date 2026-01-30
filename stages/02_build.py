import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def build_brick():
    os.makedirs("brick", exist_ok=True)
    
    print("Reading CSV...")
    df = pd.read_csv("download/CyanoMetDB_V03_2024.csv", low_memory=False)
    
    print(f"Loaded {len(df)} rows.")
    
    # Standardize SMILES column
    if 'SMILES' in df.columns:
        df['smiles'] = df['SMILES']
    elif 'SMILES_canonical' in df.columns:
        df['smiles'] = df['SMILES_canonical']
        
    # clean up string columns
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].astype(str).replace('nan', '')
            
    # Save to parquet
    output_path = "brick/cyanometdb.parquet"
    print(f"Writing to {output_path}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print("Done.")

if __name__ == "__main__":
    build_brick()
