import os
import pandas as pd
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from urllib.parse import urlparse
import mlflow
import joblib
import mlflow.sklearn
import numpy as np
from dataScienceproject.entity.config_entity import ModelEvaluationConfig
from dataScienceproject.utils.common import save_jsons,read_yaml,create_directories,get_size

class ModelEvaluation:
    def __init__(self, config: ModelEvaluationConfig):
        self.config = config
        mlflow.set_tracking_uri(os.environ.get("MLFLOW_TRACKING_URI"))
        mlflow.set_experiment("Model Evaluation")

    def eval_metrics(self, actual, predicted):
        rmse = np.sqrt(mean_squared_error(actual, predicted))
        mae = mean_absolute_error(actual, predicted)
        r2 = r2_score(actual, predicted)
        return rmse, mae, r2
    def log_into_mlflow(self):
        test_df = pd.read_csv(self.config.test_data_path)
        model=joblib.load(self.config.model_path)
        test_x=test_df.drop(self.config.target_col,axis=1)
        test_y=test_df[self.config.target_col]
        mlflow.set_registry_uri(self.config.mlflow_uri)
        tracking_url_type_store = urlparse(mlflow.get_tracking_uri()).scheme

        with mlflow.start_run():
            predicted_qualities=model.predict(test_x)
            rmse, mae, r2=self.eval_metrics(test_y,predicted_qualities)

            scores={
                "rmse": rmse,
                "mae": mae,
                "r2": r2
            }

            save_jsons(self.config.metric_file_name,scores)
            mlflow.log_params(self.config.all_params)
            mlflow.log_metric("rmse", rmse)
            mlflow.log_metric("mae", mae)
            mlflow.log_metric("r2", r2)

            if tracking_url_type_store != "file":
                mlflow.sklearn.log_model(model, "model", registered_model_name="ElasticnetWineModel")
            else:
                mlflow.sklearn.log_model(model, "model")
            