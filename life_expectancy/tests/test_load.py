"""Tests for the load module"""
import pandas as pd
import pytest

from life_expectancy.load import load_data

from . import FIXTURES_DIR


def test_load_data(eu_life_expectancy_raw):
    """Loading the raw fixture file returns its content as a DataFrame"""
    loaded = load_data(FIXTURES_DIR / "eu_life_expectancy_raw.tsv")
    pd.testing.assert_frame_equal(loaded, eu_life_expectancy_raw)
    assert not loaded.empty


def test_load_json_data(tmp_path):
    """JSON records are loaded as a DataFrame."""
    input_file = tmp_path / "sample.json"
    input_file.write_text(
        '[{"country":"PT","year":2020,"life_expectancy":80.5}]',
        encoding="utf-8",
    )

    loaded = load_data(input_file)

    assert loaded.to_dict("records") == [
        {"country": "PT", "year": 2020, "life_expectancy": 80.5}
    ]


def test_load_data_rejects_unsupported_format(tmp_path):
    """Unsupported source formats fail with a clear error."""
    with pytest.raises(ValueError, match="Unsupported input format"):
        load_data(tmp_path / "input.csv")
