import pandas as pd
import pytest

from src.ingestion.reader import FileReader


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
        "price": [150, -85, 120, 0, 75],
        "minimum_nights": [2, 1, -3, 1, 2],
        "number_of_reviews": [25, 10, None, 5, 5],
        "reviews_per_month": [2.5, 1.2, 0.0, None, None],
        "availability_365": [180, 250, 120, 400, 90],
        "room_type": [
            "Entire home/apt",
            "Private room",
            "",
            None,
            "Private room"
        ],
    })


def test_valid_csv_loads(tmp_path, dirty_airbnb_df):
    csv_file = tmp_path / "airbnb.csv"

    dirty_airbnb_df.to_csv(csv_file, index=False)

    reader = FileReader(csv_file)
    result = reader.read_csv()

    assert result.row_count == 5, "CSV should contain 5 rows"
    assert result.column_count == 8, "CSV should contain 8 columns"
    assert result.source_file == str(csv_file), (
        "source_file should match the input CSV path"
    )


def test_file_does_not_exist(tmp_path):
    csv_file = tmp_path / "airbnb.csv"

    reader = FileReader(csv_file)

    with pytest.raises(FileNotFoundError):
        reader.read_csv()


def test_directory_is_not_valid_file(tmp_path):
    reader = FileReader(tmp_path)

    with pytest.raises(ValueError):
        reader.read_csv()
