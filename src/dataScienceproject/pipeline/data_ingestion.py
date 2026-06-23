from dataScienceproject.config.configuration import ConfigurationManager
from dataScienceproject.components.data_ingestion import DataIngestion
from dataScienceproject import logger


STAGE_NAME = "Data Ingestion Stage"

class DataIngestionTrainingPipeline:
    def __init__(self):
        pass

    def initiate_data_ingestion(self):
        logger.info(f"{'>>'*20} {STAGE_NAME} {'<<'*20}")
        config = ConfigurationManager()
        data_ingestion_config = config.get_data_ingestion_config()
        data_ingestion = DataIngestion(config=data_ingestion_config)
        data_ingestion.download_file()
        data_ingestion.unzip_file()

if __name__ == "__main__":
    try:
        obj=DataIngestionTrainingPipeline()
        obj.initiate_data_ingestion()
        logger.info(f"{'>>'*20} {STAGE_NAME} completed {'<<'*20}")
    except Exception as e:
        raise e