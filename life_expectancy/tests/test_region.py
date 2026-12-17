"""Tests for region codes."""
from life_expectancy.region import Region


def test_countries_excludes_aggregate_regions():
    """The country list excludes Eurostat aggregate and territory totals."""
    countries = Region.countries()

    assert Region.PT in countries
    assert Region.XK in countries
    assert not {
        Region.DE_TOT,
        Region.EA18,
        Region.EA19,
        Region.EEA30_2007,
        Region.EEA31,
        Region.EFTA,
        Region.EU27_2007,
        Region.EU27_2020,
        Region.EU28,
        Region.FX,
    }.intersection(countries)
    assert all(isinstance(country, Region) for country in countries)
