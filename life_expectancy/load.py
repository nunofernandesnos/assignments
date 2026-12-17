"""Loading of the EU life expectancy data"""
from pathlib import Path
from typing import Callable, Dict

import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
INPUT_FILE = DATA_DIR / "eurostat_life_expect.json"


def _load_tsv(input_file: Path) -> pd.DataFrame:
    """Load a tab-separated source file."""
    return pd.read_csv(input_file, sep="\t")


def _load_json(input_file: Path) -> pd.DataFrame:
    """Load a JSON records source file."""
    return pd.read_json(input_file)


DATA_LOADERS: Dict[str, Callable[[Path], pd.DataFrame]] = {
    ".json": _load_json,
    ".tsv": _load_tsv,
}


def load_data(input_file: Path = INPUT_FILE) -> pd.DataFrame:
    """Load raw life expectancy data using the matching format loader."""
    loader = DATA_LOADERS.get(input_file.suffix.lower())
    if loader is None:
        raise ValueError(f"Unsupported input format: {input_file.suffix}")
    return loader(input_file)
