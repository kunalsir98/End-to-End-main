import os
import pandas as pd
import joblib
from sklearn.linear_model import ElasticNet
from src.datascience import logger
from src.datascience.config.configuration import ModelTrainerConfig

class ModelTrainer:
    def __init__(self, config: ModelTrainerConfig):
        self.config = config

    def train(self):
        train_data = pd.read_csv(self.config.train_data_path)
        test_data = pd.read_csv(self.config.test_data_path)

        train_x = train_data.drop(columns=[self.config.target_column])
        test_x = test_data.drop(columns=[self.config.target_column])
        train_y = train_data[self.config.target_column]
        test_y = test_data[self.config.target_column]

        lr = ElasticNet(
            alpha=self.config.alpha,
            l1_ratio=self.config.l1_ratio,
            random_state=42,
        )
        lr.fit(train_x, train_y)

        model_path = os.path.join(self.config.root_dir, self.config.model_name)
        joblib.dump(lr, model_path)

        logger.info(f"Model trained and saved at {model_path}")