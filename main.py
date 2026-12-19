from src.datascience import logger
from src.datascience.pipeline.data_ingestion import DataIngestionTraingPipeline
from src.datascience.pipeline.data_validation import DataValidationTraniningPipeline
from src.datascience.pipeline.data_transformation import DataTransformationTraningPipeline
from src.datascience.pipeline.model_trainer import ModelTrainingPipeline
from src.datascience.pipeline.model_evaluation import ModelEvaluationTraninigPipeline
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

STAGE_NAME='Data Transformation Stage'

if __name__=='__main__':
    try:
        logger.info(f'Stage {STAGE_NAME} started')
        obj=DataTransformationTraningPipeline()
        obj.initiate_data_transformation()
        logger.info(f'Stage {STAGE_NAME} completed')
    except Exception as e:
        raise e



STAGE_NAME='model trainer pipeline'

if __name__=='__main__':
    try:
        logger.info(f'STAGE {STAGE_NAME} STARTED')
        obj=ModelTrainingPipeline()
        obj.initiate_model_trainer()
        logger.info(f'STAGE {STAGE_NAME} COMPLETED')

    except Exception as e:
        raise e 


STAGE_NAME='MODEL EVALUATION STAGE'


if __name__=='__main__':
    try:
        logger.info(f'Stage {STAGE_NAME} Started')
        obj=ModelEvaluationTraninigPipeline()
        obj.inititate_model_evaluation_training_pipeline()
        logger.info(f'Stage{STAGE_NAME} Completed')
    except Exception as e:
        raise e 