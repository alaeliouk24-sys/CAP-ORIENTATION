import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "cap_orientation.db"
CSV_PATH = Path(__file__).resolve().parents[1] / "data" / "catalogue_formations.csv"

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(CSV_PATH)
    with sqlite3.connect(DB_PATH) as con:
        df.to_sql("formations", con, if_exists="replace", index=False)

def load_formations():
    with sqlite3.connect(DB_PATH) as con:
        df = pd.read_sql_query("SELECT * FROM formations", con)
    records = df.to_dict(orient="records")
    for r in records:
        r["bacs_compatibles"] = str(r["bacs_compatibles"]).split("|")
    return records

def search_formations(query):
    items = load_formations()
    q = query.lower()
    return [f for f in items if q in " ".join(str(v) for v in f.values()).lower()]
