from dataScienceproject.entity.config_entity import *
from dataScienceproject.config.configuration import ConfigurationManager
from dataScienceproject.components.data_validation import DataValidation
from dataScienceproject import logger

STAGE_NAME = "Data Validation Stage"

class DataValidationTrainingPipeline:
    def __init__(self):
        pass

    def initiate_data_validation(self):
        logger.info(f"{'>>'*20} {STAGE_NAME} {'<<'*20}")
        config_manager = ConfigurationManager()
        data_validation_config = config_manager.get_data_validation_config()
        data_validation = DataValidation(config=data_validation_config)
        data_validation.validate_data()


if __name__ == "__main__":
    try:
        config_manager = ConfigurationManager()
        data_validation_config = config_manager.get_data_validation_config()
        data_validation = DataValidation(config=data_validation_config)
        data_validation.validate_data()
        logger.info(f"{'>>'*10} {STAGE_NAME} completed {'<<'*10}")
    except Exception as e:
        raise e