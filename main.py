from dataScienceproject import logger
from dataScienceproject.pipeline.data_ingestion import DataIngestionTrainingPipeline
from dataScienceproject.pipeline.data_validation import DataValidationTrainingPipeline

STAGE_NAME = "Data Ingestion stage"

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