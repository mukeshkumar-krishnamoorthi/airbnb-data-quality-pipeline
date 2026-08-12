from src.ingestion.reader import FileReader
from src.configs.loader import load_yaml_config
from src.utils.logger import Logger


RAW_FILE_PATH = "data/raw/airbnb_dataset.csv"
FILE_CONFIG_PATH = "configs/airbnb_dataset.yaml"

# Ingestion
Logger.info("Ingest Start")
file_configs = load_yaml_config(FILE_CONFIG_PATH)
result = FileReader(
    raw_file_path=RAW_FILE_PATH, configs=file_configs).read_csv()

df = result.dataframe

Logger.info(
    "Ingest Complete",
    Source_File=result.source_file,
    Ingested_At=result.ingested_at,
    Row_Count=result.row_count,
    Column_Count=result.column_count
)
