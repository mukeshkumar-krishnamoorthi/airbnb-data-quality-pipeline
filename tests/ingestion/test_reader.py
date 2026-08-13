import pandas as pd
import pytest

from src.ingestion.reader import FileReader


@pytest.fixture
def df():
    return pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "age": [25, 30, 30, None, 200],
        "gender": ["Male", "Female", "Female", "Male", "Male"],
        "flag": [True, False, True, True, False],
    })


def test_valid_csv_loads(tmp_path, df):
    csv_file = tmp_path / "airbnb.csv"

    df.to_csv(csv_file, index=False)

    reader = FileReader(csv_file)
    result = reader.read_csv()

    assert result.row_count == 5, "CSV should contain 2 rows"
    assert result.column_count == 4, "CSV should contain 3 columns"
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
