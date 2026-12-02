from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"

table_data = pd.read_csv(RAW_DIR / "Table data.csv")
chart_data = pd.read_csv(RAW_DIR / "Chart data.csv")
totals_data = pd.read_csv(RAW_DIR / "Totals.csv")

datasets = {
"Video Performance": table_data,
"Daily Video Subscribers": chart_data,
"Daily Channel Subscribers": totals_data,
}

for name, df in datasets.items():
    print(f"\n--- {name} ---")
    print("Rows and columns:", df.shape)
    print("Column names:", df.columns.tolist())
    print(df.head())