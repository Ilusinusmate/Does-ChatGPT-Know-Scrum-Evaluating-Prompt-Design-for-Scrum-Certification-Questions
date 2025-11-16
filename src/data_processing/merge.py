import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
RAW_DIR = BASE_DIR / "data" / "raw"



def merge_all_xlsx_files(directory):
    files = directory.glob('*.xlsx')
    dfs = []
    for file in files:
        df = pd.read_excel(file)
        dfs.append(df)
    merged_df = pd.concat(dfs, ignore_index=True)
    merged_df.drop_duplicates(inplace=True)
    return merged_df


df = merge_all_xlsx_files(RAW_DIR)

df.to_excel(PROCESSED_DIR / "merged_responses.xlsx", index=False)

