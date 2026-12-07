from pathlib import Path

import pandas as pd


def load_and_clean_data(file_path):
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"Air quality CSV not found: {path.resolve()}")

    data = pd.read_csv(
        path,
        sep=";",
        decimal=",",
        na_values=["-200"],
        encoding="utf-8",
    )
    data = data.loc[:, ~data.columns.astype(str).str.startswith("Unnamed:")]

    required_columns = {"Date", "Time", "CO(GT)", "T"}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Air quality CSV is missing required columns: {missing}")

    data["Date"] = pd.to_datetime(
        data["Date"], format="%d/%m/%Y", errors="coerce"
    )
    parsed_time = pd.to_datetime(data["Time"], format="%H.%M.%S", errors="coerce")
    data = data.loc[data["Date"].notna() & parsed_time.notna()].copy()
    data["Hour"] = parsed_time.loc[data.index].dt.hour
    data["Datetime"] = data["Date"] + pd.to_timedelta(data["Hour"], unit="h")

    for column in data.columns.difference({"Date", "Time", "Datetime"}):
        data[column] = pd.to_numeric(data[column], errors="coerce")

    subset = data["Date"].between("2004-10-01", "2005-02-28")
    subset &= data["Hour"].between(7, 19)
    return data.loc[subset].sort_values("Datetime").reset_index(drop=True)