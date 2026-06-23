import os
from dataScienceproject import logger
from dataScienceproject.entity.config_entity import DataValidationConfig
import pandas as pd

class DataValidation:
    def __init__(self, config: DataValidationConfig):
        self.config = config

    def validate_data(self):
        try:
            validation_status = True

            data = pd.read_csv(self.config.unzip_data_dir)
            all_cols = list(data.columns)
            all_schema = self.config.all_schema["COLUMNS"]

            for col in all_cols:
                if col not in all_schema:
                    validation_status = False
                    break

                expected_type = all_schema[col]
                actual_type = str(data[col].dtype)

                if actual_type != expected_type:
                    validation_status = False
                    break

            with open(self.config.STATUS_FILE, "w") as f:
                f.write(f"Data Validation Status: {validation_status}")

            return validation_status

        except Exception as e:
            raise e