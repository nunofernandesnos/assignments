"""Tests for the clean module"""
import pandas as pd

from life_expectancy.clean import clean_data
from life_expectancy.region import Region


def test_clean_data(eu_life_expectancy_raw, pt_life_expectancy_expected):
    """Cleaning the raw sample for the default region gives the expected output"""
    cleaned = clean_data(eu_life_expectancy_raw)
    pd.testing.assert_frame_equal(
        cleaned.reset_index(drop=True), pt_life_expectancy_expected
    )


def test_clean_data_other_region(eu_life_expectancy_raw):
    """Cleaning for another region only keeps that region"""
    cleaned = clean_data(eu_life_expectancy_raw, Region.FR)
    assert not cleaned.empty
    assert set(cleaned["region"]) == {"FR"}


def test_clean_json_records():
    """JSON records are normalized to the same cleaned output columns."""
    raw = pd.DataFrame(
        [
            {
                "unit": "YR",
                "sex": "T",
                "age": "Y_LT1",
                "country": "PT",
                "year": 2020,
                "life_expectancy": 80.5,
                "flag": "",
                "flag_detail": None,
            }
        ]
    )

    cleaned = clean_data(raw, Region.PT)

    assert cleaned.to_dict("records") == [
        {
            "unit": "YR",
            "sex": "T",
            "age": "Y_LT1",
            "region": "PT",
            "year": 2020,
            "value": 80.5,
        }
    ]


def test_clean_data_does_not_modify_input(eu_life_expectancy_raw):
    """Cleaning must not mutate the raw DataFrame"""
    before = eu_life_expectancy_raw.copy()
    clean_data(eu_life_expectancy_raw)
    pd.testing.assert_frame_equal(eu_life_expectancy_raw, before)
