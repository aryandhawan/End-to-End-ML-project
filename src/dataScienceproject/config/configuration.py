from dataclasses import dataclass
from pathlib import Path
from urllib import request
import zipfile
import os

from dataScienceproject import logger
from dataScienceproject.utils.common import read_yaml, create_directories, get_size
from dataScienceproject.entity.config_entity import DataIngestionConfig
from dataScienceproject.entity.config_entity import DataValidationConfig, DataTransformationConfig,DataTransformationConfig, ModelTrainerConfig,ModelEvaluationConfig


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

    def get_data_validation_config(self) -> DataValidationConfig:
        config = self.config.data_validation

        create_directories([config.root_dir])

        data_validation_config = DataValidationConfig(
            root_dir=config.root_dir,
            unzip_data_dir=config.unzip_data_dir,
            STATUS_FILE=config.STATUS_FILE,
            all_schema=self.schema
        )

        return data_validation_config

    def get_data_transformation_config(self)->DataTransformationConfig:
        config = self.config.data_transformation
        create_directories([config.root_dir])
        return DataTransformationConfig(
            root_dir=config.root_dir,
            data_path=config.data_path
        )

    def get_model_trainer_config(self) -> ModelTrainerConfig:
        config = self.config.model_trainer
        params=self.params.ElasticNet
        schema=self.schema.TARGET_COLUMN.name

        create_directories([config.root_dir])

        model_trainer_config = ModelTrainerConfig(
            root_dir=config.root_dir,
            train_data_path=config.train_data_path,
            test_data_path=config.test_data_path,
            model_name=config.model_name,
            alpha=params.alpha,
            l1_ratio=params.l1_ratio,
            target_column=schema
        )

        return model_trainer_config

    def get_model_evaluation_config(self) -> ModelEvaluationConfig:
        config=self.config.model_evaluation
        params=self.params.ElasticNet
        schema=self.schema.TARGET_COLUMN

        create_directories([config.root_dir])

        model_evaluation_config=ModelEvaluationConfig(
            root_dir=Path(config.root_dir),
            test_data_path=Path(config.test_data_path),
            model_path=Path(config.model_path),
            metric_file_name=Path(config.metric_file_name),
            all_params=params,
            target_col=schema.name,
            mlflow_uri=os.environ.get("MLFLOW_TRACKING_URI")
        )

        return model_evaluation_config