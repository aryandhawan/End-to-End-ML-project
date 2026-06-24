import pandas as pd
import os 
from dataScienceproject import logger
from sklearn.linear_model import ElasticNet
import joblib
from dataScienceproject.config.configuration import ModelTrainerConfig

class ModelTrainer: 
    def __init__(self, config: ModelTrainerConfig):
        self.config=config

    def train(self):
        train_df=pd.read_csv(self.config.train_data_path)
        test_df=pd.read_csv(self.config.test_data_path)

        train_x=train_df.drop(columns=[self.config.target_column],axis=1)
        train_y=train_df[self.config.target_column]

        test_x=test_df.drop(columns=[self.config.target_column],axis=1)
        test_y=test_df[self.config.target_column]

        model=ElasticNet(alpha=self.config.alpha,l1_ratio=self.config.l1_ratio)
        model.fit(train_x,train_y)

        os.makedirs(self.config.root_dir,exist_ok=True)
        model_path=os.path.join(self.config.root_dir,self.config.model_name)
        joblib.dump(model,model_path)