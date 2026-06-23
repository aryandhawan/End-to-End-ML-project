from dataclasses import dataclass
from pathlib import Path
from urllib import request
import zipfile
import os

from dataScienceproject import logger
from dataScienceproject.utils.common import read_yaml, create_directories, get_size
from dataScienceproject.entity.config_entity import DataIngestionConfig

class ConfigurationManager:
    def __init__(
        self,
        config_file_path=Path("config/config.yaml"),
        params_file_path=Path("params.yaml"),
        schema_file_path=Path("schema.yaml")
    ):
        self.config = read_yaml(config_file_path)
        self.params = read_yaml(params_file_path)
        self.schema = read_yaml(schema_file_path)

        create_directories([self.config.artifact_root])

    def get_data_ingestion_config(self) -> DataIngestionConfig:
        config = self.config.data_ingestion

        create_directories([config.root_dir])

        data_ingestion_config = DataIngestionConfig(
            root_dir=config.root_dir,
            source_URL=config.source_URL,
            local_data_file=config.local_data_file,
            unzip_dir=config.unzip_dir
        )

        return data_ingestion_config