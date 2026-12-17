from src.datascience import logger
from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.data_validation import DataValidation

STAGE_NAME='Data Validation Stage'

class DataValidationTraniningPipeline:
    def __init__(self):
        pass

    def initiate_training_pipeline(self):
        config=ConfigurationManager()
        data_validation_config=config.get_data_validation_config()
        data_validation=DataValidation(config=data_validation_config)
        data_validation.validate_all_columns()


if __name__=='__main__':
    try:
        logger.info(f'STAGE {STAGE_NAME} STARTED')
        obj=DataValidationTraniningPipeline()
        obj.initiate_training_pipeline()
        logger.info(f'STAGE {STAGE_NAME} COMPLETED')
    except Exception as e:
        logger.exception(e)
        raise e