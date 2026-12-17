"""Cleaning of the EU life expectancy data"""
import pandas as pd

from life_expectancy.region import Region

DEFAULT_REGION = Region.PT
ID_COLUMNS = ["unit", "sex", "age", "region"]


def clean_data(raw: pd.DataFrame, region: Region = DEFAULT_REGION) -> pd.DataFrame:
    """Reshape the raw data to long format, clean it and select one region."""
    if {"country", "life_expectancy"}.issubset(raw.columns):
        long = raw.rename(
            columns={"country": "region", "life_expectancy": "value"}
        ).copy()
        long = long[ID_COLUMNS + ["year", "value"]]
        long["value"] = pd.to_numeric(long["value"], errors="coerce")
    else:
        # The TSV packs unit, sex, age, and region into its first column.
        first_column = raw.columns[0]
        wide = raw.copy()
        wide[ID_COLUMNS] = wide[first_column].str.split(",", expand=True)
        wide = wide.drop(columns=first_column)
        long = wide.melt(id_vars=ID_COLUMNS, var_name="year", value_name="value")
        long["value"] = pd.to_numeric(
            long["value"].str.extract(r"(\d+\.?\d*)", expand=False),
            errors="coerce",
        )

    long["year"] = pd.to_numeric(long["year"].astype(str).str.strip(), errors="coerce")
    long = long.dropna(subset=["value"])
    long = long.dropna(subset=["year"])
    long["year"] = long["year"].astype(int)

    return long[long["region"] == region.value]
