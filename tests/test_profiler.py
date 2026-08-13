import pandas as pd
import pytest

from src.profiler.profiler import DataProfiler


@pytest.fixture
def dirty_airbnb_df():
    return pd.DataFrame({
        "id": [1001, 1002, 1003, 1004, 1004],
        "name": [
            "Cozy Apartment",
            None,
            "Brooklyn Home",
            "Luxury Room",
            "Luxury Room"
        ],
        "price": [100, -85, 110, 130, 1000],
        "minimum_nights": [2, 1, -3, 1, 2],
        "number_of_reviews": [25, 10, None, 5, 5],
        "reviews_per_month": [2.5, 1.2, 0.0, None, None],
        "availability_365": [180, 250, 120, "90", "test"],
        "room_type": [
            "Entire home/apt",
            "Private room",
            "",
            None,
            "Private room"
        ],
    })


def test_rejects_empty_dataframe():
    with pytest.raises(ValueError, match="DataProfiler requires a non-empty DataFrame"):
        DataProfiler(pd.DataFrame())


def test_dataset_summary_counts(dirty_airbnb_df):
    summary = DataProfiler(dirty_airbnb_df).dataset_summary()

    assert summary["total_rows"] == 5
    assert summary["total_cols"] == 8
    assert summary["missing_cells"] == 5


def test_numeric_column_profile_flags_outlier(dirty_airbnb_df):
    profile = DataProfiler(dirty_airbnb_df).profile_column("price")

    assert profile["missing"] == 0
    assert profile["min"] == -85
    assert profile["max"] == 1000
    assert profile["outliers_iqr"] == 2


def test_categorical_column_profile(dirty_airbnb_df):
    profile = DataProfiler(dirty_airbnb_df).profile_column('room_type')

    assert profile['top_value'] == "Private room"
    assert profile['empty_string'] == 1


def test_profile_column_unknown_column_raises(dirty_airbnb_df):
    with pytest.raises(KeyError):
        DataProfiler(dirty_airbnb_df).profile_column("does_not_exist")


def test_column_summary_shape(dirty_airbnb_df):
    summary = DataProfiler(dirty_airbnb_df).column_summary()

    assert list(summary['Column']) == list(dirty_airbnb_df.columns)
    assert len(summary) == dirty_airbnb_df.shape[1]


def test_column_type_anomaly(dirty_airbnb_df):
    profile = DataProfiler(dirty_airbnb_df).profile_column("availability_365")

    assert profile["observed_types"] == {
        "int": 3,
        "str": 2,
    }
    assert profile["type_count"] == 2
    assert profile["type_anomaly"] is True
