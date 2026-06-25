from dataScienceproject import logger
from dataScienceproject.pipeline.data_ingestion import DataIngestionTrainingPipeline
from dataScienceproject.pipeline.data_validation import DataValidationTrainingPipeline
from dataScienceproject.pipeline.data_transformation import DataTransformationTrainingPipeline
from dataScienceproject.pipeline.model_trainer import ModelTrainerTrainingPipeline
from dataScienceproject.pipeline.model_evaluation import ModelEvaluationPipeline
STAGE_NAME="Data Ingestion stage"

if __name__ == "__main__":
    try:
        obj=DataIngestionTrainingPipeline()
        obj.initiate_data_ingestion()
        logger.info(f"{'>>'*20} {STAGE_NAME} completed {'<<'*20}")
    except Exception as e:
        raise e

STAGE_NAME="Data Validation stage"

try:
    obj=DataValidationTrainingPipeline()
    obj.initiate_data_validation()
    logger.info(f"{'>>'*20} {STAGE_NAME} completed {'<<'*20}")
    obj.initiate_data_validation()

except Exception as e:
    raise e

STAGE_NAME="Data transformation stage"

try:
    obj=DataTransformationTrainingPipeline()
    obj.initiate_data_transformation()
    logger.info(f"{'>>'*20} {STAGE_NAME} completed {'<<'*20}")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Model training stage"

try:
    obj=ModelTrainerTrainingPipeline()
    obj.initiate_model_trainer()
    logger.info(f"{'>>'*10} {STAGE_NAME} completed {'<<'*10}")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Model evaluation stage"

try:
    logger.info(f"{'>>'*10} {STAGE_NAME} started {'<<'*10}")
    model_evaluation_pipeline=ModelEvaluationPipeline()
    model_evaluation_pipeline.initiate_model_evaluation()
    logger.info(f"{'>>'*10} {STAGE_NAME} completed {'<<'*10}")
except Exception as e:
    raise e