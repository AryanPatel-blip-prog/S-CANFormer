
from pathlib import Path
import yaml

class ConfigManager:
    def __init__(self, config_dir: Path):
        self.config_dir = Path(config_dir)

    def load(self, filename: str):
        with open(self.config_dir / filename, "r") as f:
            return yaml.safe_load(f)
