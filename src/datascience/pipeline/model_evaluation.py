from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.model_evaluation import ModelEvaluation
from src.datascience import logger


STAGE_NAME='MODEL EVALUATION STAGE'

class ModelEvaluationTraninigPipeline:
    def __init__(self):
        pass 

    def inititate_model_evaluation_training_pipeline(self):
        config=ConfigurationManager()
        model_evaluation_config=config.get_model_evaluation_config()
        model_evaluation_config=ModelEvaluation(config=model_evaluation_config)
        model_evaluation_config.log_into_mlflow()


if __name__=='__main__':
    try:
        logger.info(f'Stage {STAGE_NAME} Started')
        obj=ModelEvaluationTraninigPipeline
        obj.inititate_model_evaluation_training_pipeline()
        logger.info(f'Stage{STAGE_NAME} Completed')
    except Exception as e:
        raise e 
        