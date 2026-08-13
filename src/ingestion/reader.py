import pandas as pd

from pathlib import Path
from datetime import datetime, timezone
from dataclasses import dataclass


@dataclass
class IngestResult:
    dataframe: pd.DataFrame
    source_file: str
    ingested_at: datetime
    row_count: int
    column_count: int


class FileReader:
    def __init__(self, raw_file_path, configs=None):
        self.path = Path(raw_file_path)
        self.configs = configs

    def read_csv(self) -> IngestResult:
        self._check_file_exist()
        self._check_is_file()
        self._require_file_format()

        dataframe = pd.read_csv(self.path)

        return IngestResult(
            dataframe=dataframe,
            source_file=str(self.path),
            ingested_at=datetime.now(timezone.utc),
            row_count=len(dataframe),
            column_count=len(dataframe.columns),
        )

    def _check_file_exist(self):
        if not self.path.exists():
            raise FileNotFoundError(f"Input file not found: {self.path}")
        return True

    def _check_is_file(self):
        if not self.path.is_file():
            raise ValueError(f"Input path is not a file: {self.path}")

    def _require_file_format(self):
        if self.configs is None:
            return True

        file_format = self.path.suffix.lower().lstrip(".")
        expected_format = self.configs["dataset"]["format"].lower()

        if file_format != expected_format:
            raise ValueError(
                f"Invalid file format: expected '{expected_format}', "
                f"got '{file_format}'"
            )
