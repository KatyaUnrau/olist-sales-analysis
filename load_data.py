import sqlite3
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
conn = sqlite3.connect("olist.db")

for csv_path in DATA_DIR.glob("*.csv"):
    table = csv_path.stem.replace("olist_", "").replace("_dataset", "")
    df = pd.read_csv(csv_path)
    df.to_sql(table, conn, if_exists="replace", index=False)
    print(f"{table}: {len(df)} строк")

conn.close()