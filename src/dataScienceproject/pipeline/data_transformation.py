from pathlib import Path
from dataScienceproject.entity.config_entity import *
from dataScienceproject.config.configuration import ConfigurationManager
from dataScienceproject.components.data_transformation import DataTransformation
from dataScienceproject import logger

STAGE_NAME = "Data Transformation Stage"

class DataTransformationTrainingPipeline:
    def __init__(self):
        pass 

    def initiate_data_transformation(self):
        try:
            with open(Path("artifacts/data_validation/status.txt"),'r') as f:
                status=f.read().split()[-1]
            if status=="True":

                config=ConfigurationManager()
                data_transformation_config=config.get_data_transformation_config()
                data_transformation=DataTransformation(config=data_transformation_config)
                data_transformation.train_test_splitting()
            else:
                    raise Exception("your data Schema is not validated please validate your data schema first")
        except Exception as e:
            raise e