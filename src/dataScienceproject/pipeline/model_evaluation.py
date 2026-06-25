from dataScienceproject.config.configuration import ConfigurationManager
from dataScienceproject.entity.config_entity import ModelEvaluationConfig
from dataScienceproject.components.model_evaluation import ModelEvaluation
from dataScienceproject import logger

STAGE_NAME="Model Evaluation Stage"

class ModelEvaluationPipeline:
    def __init__(self):
        pass 

    def initiate_model_evaluation(self):
        try:
            logger.info(f">>>>> stage {STAGE_NAME} started <<<<<")
            config=ConfigurationManager()
            self.model_eval_config=config.get_model_evaluation_config()
            model_eval=ModelEvaluation(config=self.model_eval_config)
            model_eval.log_into_mlflow()
            logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<\n\nx==========x")
        except Exception as e:
            logger.exception(e)
            raise e