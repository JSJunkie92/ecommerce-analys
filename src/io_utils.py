from pathlib import Path
import pandas as pd


def load_data(file_path):
    """Läser in försäljningsdata och gör grundläggande datakontroller."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Hittar inte datafilen: {path}")

    data = pd.read_csv(path)

    required_columns = {
        "order_id", "date", "city", "category",
        "price", "units", "revenue"
    }
    missing = required_columns.difference(data.columns)
    if missing:
        raise ValueError(f"Följande kolumner saknas i CSV-filen: {sorted(missing)}")

    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    if data["date"].isna().any():
        raise ValueError("Det finns datum som inte kunde läsas in.")

    return data
