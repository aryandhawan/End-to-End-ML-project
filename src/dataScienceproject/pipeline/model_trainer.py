from dataScienceproject.entity.config_entity import *
from dataScienceproject.config.configuration import ConfigurationManager
from dataScienceproject.components.model_trainer import ModelTrainer
from dataScienceproject import logger

STAGE_NAME = "Model Training Stage"

class ModelTrainerTrainingPipeline:
    def __init__(self):
        pass

    def initiate_model_trainer(self):
        config_manager = ConfigurationManager()
        model_trainer_config = config_manager.get_model_trainer_config()
        model_trainer = ModelTrainer(config=model_trainer_config)
        model_trainer.train()
