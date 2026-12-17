from src.datascience import logger
from src.datascience.pipeline.data_ingestion import DataIngestionTraingPipeline
from src.datascience.pipeline.data_validation import DataValidationTraniningPipeline
from src.datascience.config.configuration import ConfigurationManager


STAGE_NAME='Data Ingestion Stage'

if __name__=='__main__':
    try:
        logger.info(f' Stage {STAGE_NAME} started')
        data_ingestion=DataIngestionTraingPipeline()
        data_ingestion.initiate_data_ingestion()
        logger.info(f'Stage {STAGE_NAME} completed')
    except Exception as e:
        logger.exception(e)
        raise e 



STAGE_NAME='Data Validation Stage'

if __name__=='__main__':
    try:
        logger.info(f'STAGE {STAGE_NAME} STARTED')
        obj=DataValidationTraniningPipeline()
        obj.initiate_training_pipeline()
        logger.info(f'STAGE {STAGE_NAME} COMPLETED')
    except Exception as e:
        logger.exception(e)
        raise e