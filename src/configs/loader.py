from typing import Union
from pathlib import Path
import yaml


def load_yaml_config(path: Union[str, Path]):
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    with open(path, 'r', encoding="utf-8") as f:
        return yaml.safe_load(f)
