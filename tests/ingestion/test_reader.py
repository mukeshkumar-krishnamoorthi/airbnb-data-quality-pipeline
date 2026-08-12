import pandas as pd
import pytest

from src.ingestion.reader import FileReader
from src.configs.loader import load_yaml_config


@pytest.fixture
def df():
    return pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "age": [25, 30, 30, None, 200],
        "gender": ["Male", "Female", "Female", "Male", "Male"],
        "flag": [True, False, True, True, False],
    })


def test_valid_csv_loads(tmp_path):
    csv_file = tmp_path / "airbnb.csv"

    csv_file.write_text(
        "id,name,price\n"
        "1,Alice,100\n"
        "2,Bob,200\n"
    )

    reader = FileReader(csv_file)
    result = reader.read_csv()

    assert result.row_count == 2
    assert result.column_count == 3
    assert result.source_file == str(csv_file)
