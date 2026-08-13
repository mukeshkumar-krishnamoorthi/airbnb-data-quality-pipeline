from src.configs.loader import load_yaml_config
from src.ingestion.reader import FileReader
from src.utils.writer import FileWriter
from src.utils.logger import Logger
from src.profiler.profiler import DataProfiler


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

# Profiler
Logger.info("Start profiling")
profiler = DataProfiler(df)
profiler.print_report()

FileWriter.csv(
    profiler.column_summary(),
    "reports/profiling/column_summary.csv")
FileWriter.json(
    profiler.to_report(),
    "reports/profiling/profile_report.json"
)
Logger.info(
    "Profiling Completed",
    column_summary="reports/profiling/column_summary.csv",
    profile_report="reports/profiling/profile_report.json",
)
