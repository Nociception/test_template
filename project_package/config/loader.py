from pathlib import Path
from project_package.utils.errors import ConfigError


def load_config(path="config.toml"):
    path_obj = Path(path)
    if not path_obj.is_file():
        raise ConfigError(f"Config file not found: {path}")
    return None
