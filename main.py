from src.datascience import logger
from src.datascience.pipeline.data_ingestion import DataIngestionTraingPipeline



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